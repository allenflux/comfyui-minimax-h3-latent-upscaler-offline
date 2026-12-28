"""CPU checkpoint and ComfyUI queue regressions. Put ComfyUI on PYTHONPATH."""
import asyncio
import importlib
from pathlib import Path
import sys
import tempfile
from types import ModuleType
import unittest
from unittest.mock import patch

import torch


class Checkpoints(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from comfy.cli_args import args
        with patch.object(args, "cpu", True):
            import nodes
            import execution
            from comfy_extras.nodes_preview_any import PreviewAny
            pkg = ModuleType("checkpoint_test")
            pkg.__path__ = [str(Path(__file__).resolve().parents[1])]
            sub = ModuleType("checkpoint_test.nodes")
            sub.__path__ = [str(Path(pkg.__path__[0]) / "nodes")]
            with patch.dict(sys.modules, {pkg.__name__: pkg, sub.__name__: sub}):
                cls.m = importlib.import_module(sub.__name__ + ".minimax_h3_latent_upscaler_2d")
        cls.nodes, cls.execution, cls.preview = nodes, execution, PreviewAny
        cls.node = cls.m.MinimaxH3LatentUpscalerNode2D

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "tiny.pth"
        paths = self.m.folder_paths
        self.enterContext(patch.dict(paths.folder_names_and_paths, {
            "latent_upscale_models": ([tmp.name], {".pth"}),
        }))
        self.enterContext(patch.dict(paths.filename_list_cache, clear=True))
        self.enterContext(patch.dict(self.m.MODEL_CACHE, clear=True))

    def network(self, dual, kernels, temporal):
        return self.m.VideoLatentResizer(
            in_channels=24, channels=32, in_blocks=8, out_blocks=8,
            use_coord=dual, use_se=dual, use_dual_scale=dual,
            embed_dim=128 if dual else 64, use_large_kernel=kernels,
            use_post_refine=dual, temporal_every=2 if temporal else 0,
            use_multiscale_temporal=dual,
        ).eval()

    def round_trip(self, dual, kernels, temporal):
        original = self.network(dual, kernels, temporal)
        torch.save({"model": original.state_dict()}, self.path)
        loaded = self.m.load_model(self.path.name, torch.device("cpu"), "fp32")
        self.assertEqual(list(original.state_dict()), list(loaded.state_dict()))
        for side in (loaded.resizer.in_blocks, loaded.resizer.out_blocks):
            self.assertEqual(len(side), 10 if kernels else 8)
            self.assertEqual([i for i, b in enumerate(side) if isinstance(b, self.m.LargeKernelBlock)],
                             [3, 7] if kernels else [])
        x = torch.randn(1, 24, 2, 3, 4)
        embedded = []
        hook = loaded.resizer.embed.register_forward_pre_hook(lambda _, args: embedded.append(args))
        self.addCleanup(hook.remove)
        with torch.no_grad():
            actual = loaded(x, scale=1.5)
            expected = original(x, scale=1.5)
        self.assertEqual(tuple(actual.shape), (1, 24, 2, 4, 6))
        torch.testing.assert_close(actual, expected)
        if not dual:
            self.assertEqual(len(embedded[0]), 1)
            torch.testing.assert_close(embedded[0][0], torch.tensor([[0.5]]))

    def test_legacy(self):
        self.round_trip(False, False, True)

    def test_legacy_spatial_with_kernels(self):
        self.round_trip(False, True, False)

    def test_dual_plain(self):
        self.round_trip(True, False, False)

    def test_dual_with_kernels(self):
        self.round_trip(True, True, True)

    def test_identity_precedes_alignment(self):
        latent = {"samples": torch.randn(1, 24, 45, 80)}
        for size in ({"mode": {"mode": "scale by multiplier", "scale": 1.0}}, {"scale": 1.0}):
            out = self.node.execute(latent, self.path.name, align=32, force_unload=True,
                                    device="cpu", precision="fp32", **size)
            self.assertIs(out[0], latent)

    def test_old_and_new_prompts(self):
        torch.save(self.network(False, False, True).state_dict(), self.path)
        base = dict(model_name=self.path.name, device="cpu", precision="fp32")
        modern = {"mode": "scale by multiplier", "mode.scale": 1.5, "sharpness": 1,
                  "temporal_chunking": "single pass", "align": 32, "force_unload": True}
        with patch.dict(self.nodes.NODE_CLASS_MAPPINGS, {
            self.node.__name__: self.node, "PreviewAny": self.preview,
        }):
            for opts in ({"scale": 1.5}, modern):
                prompt = {
                    "1": {"class_type": "EmptyLatentImage", "inputs": {
                        "width": 128, "height": 128, "batch_size": 1}},
                    "2": {"class_type": self.node.__name__, "inputs": {
                        **base, **opts, "latent": ["1", 0]}},
                    "3": {"class_type": "PreviewAny", "inputs": {"source": ["2", 0]}},
                }
                result = asyncio.run(self.execution.validate_prompt("test", prompt, None))
                self.assertTrue(result[0], result[3])
        latent = {"samples": torch.randn(1, 24, 4, 6)}
        out = self.node.execute(latent=latent, scale=1.5, **base)
        self.assertEqual(out[0]["samples"].shape, (1, 24, 6, 9))

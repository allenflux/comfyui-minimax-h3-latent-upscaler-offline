"""CPU contract tests. Put the ComfyUI root on PYTHONPATH."""
import importlib
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import torch
from comfy.cli_args import args


class Upscale(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        package = ModuleType("resizer_test")
        package.__path__ = [str(root)]
        sub = ModuleType("resizer_test.nodes")
        sub.__path__ = [str(root / "nodes")]
        with patch.object(args, "cpu", True), patch.dict(sys.modules, {
            package.__name__: package, sub.__name__: sub,
        }):
            cls.module = importlib.import_module(sub.__name__ + ".minimax_h3_latent_upscaler_2d")
        cls.node = cls.module.MinimaxH3LatentUpscalerNode2D

    def test_empty_model_choice_is_workspace_independent(self):
        paths = self.module.folder_paths
        with patch.object(paths, "get_filename_list", return_value=[]):
            for root in ("/tmp/workspace-a", "/tmp/workspace-b"):
                with patch.object(paths, "get_folder_paths", return_value=[root]):
                    self.assertEqual(self.module.scan_models(), [
                        "(place models in: models/latent_upscale_models)"
                    ])
        with patch.object(paths, "get_filename_list", return_value=["real.pth", "notes.txt"]):
            self.assertEqual(self.module.scan_models(), ["real.pth"])

    def test_schema(self):
        with patch.object(self.module, "scan_models", return_value=["demo.safetensors"]):
            schema = self.node.define_schema()
        self.assertEqual(schema.node_id, "MinimaxH3LatentUpscalerNode2D")
        self.assertEqual([field.id for field in schema.inputs], [
            "latent", "model_name", "mode", "sharpness", "align",
            "temporal_chunking", "force_unload", "device", "precision", "scale",
        ])
        self.assertEqual(len(schema.outputs), 1)

    def resize(self, samples, mode):
        return self.node.execute(
            {"samples": samples}, "demo.safetensors", mode, 16, True, "cpu", "fp32",
            sharpness=2, temporal_chunking={"temporal_chunking": "chunked", "chunk_frames": 4},
        )[0]["samples"]

    def test_aligned_identity_needs_no_weights(self):
        with patch.object(self.module, "load_model") as load:
            samples = torch.zeros(1, 24, 4, 4)
            self.assertIs(self.resize(samples, {"mode": "scale by multiplier", "scale": 1}), samples)
            load.assert_not_called()

    def test_alignment_cannot_shrink_an_upscale(self):
        latent = {"samples": torch.zeros(1, 24, 36, 36)}
        for mode in ({"mode": "scale by multiplier", "scale": 1.05},
                     {"mode": "megapixels", "megapixels": 0.35}):
            with self.subTest(mode=mode), patch.object(self.module, "load_model") as load:
                with self.assertRaisesRegex(ValueError, "512x512.*576x576"):
                    self.node.execute(latent, "demo.safetensors", mode, align=256, device="cpu")
                load.assert_not_called()

    def test_target_cannot_shrink_one_axis_while_enlarging_the_other(self):
        samples = torch.zeros(1, 24, 2, 6, 8)
        for width, height in ((224, 64), (64, 192)):
            with self.subTest(width=width, height=height), patch.object(self.module, "load_model") as load:
                with self.assertRaisesRegex(ValueError, "would shrink"):
                    self.resize(samples, {"mode": "target dimensions", "width": width, "height": height})
                load.assert_not_called()

    def test_target_can_keep_one_axis_unchanged(self):
        samples = torch.zeros(1, 24, 6, 8)
        model = Mock(resizer=SimpleNamespace(tier_dim=0))
        model.side_effect = lambda x, **kw: x.new_zeros(*x.shape[:3], *kw["target_hw"])
        with patch.object(self.module, "load_model", return_value=model):
            result = self.resize(samples, {"mode": "target dimensions", "width": 224, "height": 96})
        self.assertEqual(result.shape, (1, 24, 6, 14))

    def test_dynamic_dimensions_and_chunk_controls(self):
        model = Mock(resizer=SimpleNamespace(tier_dim=2))
        model.side_effect = lambda x, **kw: x.new_zeros(*x.shape[:3], *kw["target_hw"])
        with patch.object(self.module, "load_model", return_value=model):
            for shape in ((1, 24, 4, 4), (1, 24, 5, 4, 4)):
                result = self.resize(torch.zeros(shape),
                                     {"mode": "target dimensions", "height": 96, "width": 128})
                self.assertEqual(result.shape, (*shape[:-2], 6, 8))
                self.assertEqual(model.call_args.kwargs["tier"], 2)
                self.assertEqual(model.call_args.kwargs["chunk_frames"], 4)

    def test_budget_rejection_precedes_model_load(self):
        with patch.object(self.module._om, "check_allocation", side_effect=MemoryError), \
                patch.object(self.module, "load_model") as load:
            with self.assertRaises(MemoryError):
                self.resize(torch.ones(1, 24, 4, 4), {"mode": "scale by multiplier", "scale": 2})
            load.assert_not_called()

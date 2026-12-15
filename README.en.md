# MiniMax H3 Latent Upscaler

[简体中文](README.md) · English

## About

Upscale MiniMax H3 video latents with 2D or 3D models. Split long sequences in time or tile large frames in space.

**Features**

- Choose between 2D and 3D latent upscalers
- Set precision and enable temporal chunking for 3D upscaling
- Adjust tile overlap and feathering at spatial seams

<a name="catalog"></a>

[Browse all 5 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Upscale video latents in temporal chunks</summary>

1. Connect the video latent.
2. Choose a 3D upscaling model.
3. Enable temporal chunking.
4. Decode and preview the result.

Nodes · [Minimax H3 Latent Upscaler (3D)](docs-en/ports-01.md#node-5)

![Upscale video latents in temporal chunks (Chinese diagram)](docs-cn/art/workflow.svg)

![Minimax H3 Latent Upscaler (3D) wiring diagram](docs-cn/art/node-005.svg)

</details>

<details>
<summary>Preview tile overlap</summary>

Preview the tile grid with `overlap_ratio` set to `0.25` and `fade_ratio` to `0.5`.

Example node · [MMH3 Spatial Split Params](docs-en/ports-01.md#node-1)

![Preview tile overlap](docs-cn/art/node-001.svg)

</details>

## ComfyUI workflow

[Preview tile overlap · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/066-h3-tile-plan.json)

The preview should contain `320x256`.

[Upscale video latents to a target resolution · JSON](workflow_templates/minimax_h3_i2v_Latent%20Upscaler%20example%20workflow2.json) · [Upscale a reference-guided video to one megapixel · JSON](workflow_templates/minimax_h3_r2v_Latent%20Upscaler%20example%20workflow3.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-minimax-h3-latent-upscaler-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Minimax H3 Latent Upscaler (3D)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)

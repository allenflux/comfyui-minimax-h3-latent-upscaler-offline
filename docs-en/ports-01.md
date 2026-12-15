# MiniMax H3 Latent Upscaler · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MMH3 Spatial Split Params](#node-1) | `MMH3SpatialSplitParamsV10` | 6 / 0 | `H3_SPATIAL_PARAM_V10` · `STRING` |
| [MMH3 Split Upscale](#node-2) | `MMH3SplitUpscale` | 9 / 3 | `LATENT` |
| [MMH3 Temporal Split Params](#node-3) | `MMH3TemporalSplitParamsV10` | 5 / 0 | `H3_TEMPORAL_PARAM_V10` |
| [Minimax H3 Latent Upscaler (2D)](#node-4) | `MinimaxH3LatentUpscalerNode2D` | 5 / 0 | `LATENT` |
| [Minimax H3 Latent Upscaler (3D)](#node-5) | `MinimaxH3LatentUpscaler3D` | 8 / 0 | `*` |

<a name="node-1"></a>

### MMH3 Spatial Split Params

Workflow ID `MMH3SpatialSplitParamsV10` · Menu `latent/upscale/minimax`

![MMH3 Spatial Split Params · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tile_width` | `INT` | 64 to 16384 |
| Required | `tile_height` | `INT` | 64 to 16384 |
| Required | `overlap_ratio` | `FLOAT` | 0.0 to 0.9 |
| Required | `fade_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `min_tile_size` | `INT` | 0 to 16384 |
| Required | `seam_denoise` | `FLOAT` | 0.1 to 1.0 |
| Output 1 | `spatial_split_param` | `H3_SPATIAL_PARAM_V10` | — |
| Output 2 | `grid_preview` | `STRING` | Text |

<a name="node-2"></a>

### MMH3 Split Upscale

Workflow ID `MMH3SplitUpscale` · Menu `latent/upscale/minimax`

![MMH3 Split Upscale · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `noise` | `NOISE` | — |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `seam_polish` | `COMBO` | Dropdown |
| Required | `color_match` | `BOOLEAN` | Boolean |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `temporal_split_param` | `H3_TEMPORAL_PARAM_V10` | — |
| Optional | `spatial_split_param` | `H3_SPATIAL_PARAM_V10` | — |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-3"></a>

### MMH3 Temporal Split Params

Workflow ID `MMH3TemporalSplitParamsV10` · Menu `latent/upscale/minimax`

![MMH3 Temporal Split Params · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chunk_frames` | `INT` | 5 to 100000 |
| Required | `temporal_overlap_frames` | `INT` | 0 to 100000 |
| Required | `anchor_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `motion_anchor_frames` | `COMBO` | Dropdown |
| Required | `identity_anchor_frames` | `INT` | 0 to 240 |
| Output 1 | `temporal_split_param` | `H3_TEMPORAL_PARAM_V10` | — |

<a name="node-4"></a>

### Minimax H3 Latent Upscaler (2D)

Workflow ID `MinimaxH3LatentUpscalerNode2D` · Menu `video/MinimaxH3`

![Minimax H3 Latent Upscaler (2D) · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 1.0 to 4.0 |
| Required | `device` | `COMBO` | `cuda` / `cpu` |
| Required | `precision` | `COMBO` | `fp32` / `fp16` / `bf16` |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-5"></a>

### Minimax H3 Latent Upscaler (3D)

Workflow ID `MinimaxH3LatentUpscaler3D` · Menu `video/MinimaxH3`

![Minimax H3 Latent Upscaler (3D) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `*` | Wildcard |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| Required | `align` | `INT` | 1 to 512 |
| Required | `enable_temporal_chunking` | `BOOLEAN` | Boolean |
| Required | `force_unload` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Output 1 | `latent` | `*` | Wildcard |

[Node index](nodes.md)

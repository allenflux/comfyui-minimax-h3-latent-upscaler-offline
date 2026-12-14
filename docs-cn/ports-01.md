# MiniMax H3 Latent Upscaler · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MMH3 Spatial Split Params](#node-1) | `MMH3SpatialSplitParamsV10` | 6 / 0 | `H3_SPATIAL_PARAM_V10` · `STRING` |
| [MMH3 Split Upscale](#node-2) | `MMH3SplitUpscale` | 9 / 3 | `LATENT` |
| [MMH3 Temporal Split Params](#node-3) | `MMH3TemporalSplitParamsV10` | 5 / 0 | `H3_TEMPORAL_PARAM_V10` |
| [Minimax H3 Latent Upscaler (2D)](#node-4) | `MinimaxH3LatentUpscalerNode2D` | 5 / 0 | `LATENT` |
| [Minimax H3 Latent Upscaler (3D)](#node-5) | `MinimaxH3LatentUpscaler3D` | 8 / 0 | `*` |

<a name="node-1"></a>

### MMH3 Spatial Split Params

工作流标识 `MMH3SpatialSplitParamsV10`　·　菜单 `latent/upscale/minimax`

![MMH3 Spatial Split Params · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tile_width` | `INT` | 64 ～ 16384 |
| 必填 | `tile_height` | `INT` | 64 ～ 16384 |
| 必填 | `overlap_ratio` | `FLOAT` | 0.0 ～ 0.9 |
| 必填 | `fade_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min_tile_size` | `INT` | 0 ～ 16384 |
| 必填 | `seam_denoise` | `FLOAT` | 0.1 ～ 1.0 |
| 输出 1 | `spatial_split_param` | `H3_SPATIAL_PARAM_V10` | — |
| 输出 2 | `grid_preview` | `STRING` | 文本 |

<a name="node-2"></a>

### MMH3 Split Upscale

工作流标识 `MMH3SplitUpscale`　·　菜单 `latent/upscale/minimax`

![MMH3 Split Upscale · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `noise` | `NOISE` | — |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `seam_polish` | `COMBO` | 下拉选项 |
| 必填 | `color_match` | `BOOLEAN` | 布尔值 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `temporal_split_param` | `H3_TEMPORAL_PARAM_V10` | — |
| 可选 | `spatial_split_param` | `H3_SPATIAL_PARAM_V10` | — |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-3"></a>

### MMH3 Temporal Split Params

工作流标识 `MMH3TemporalSplitParamsV10`　·　菜单 `latent/upscale/minimax`

![MMH3 Temporal Split Params · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chunk_frames` | `INT` | 5 ～ 100000 |
| 必填 | `temporal_overlap_frames` | `INT` | 0 ～ 100000 |
| 必填 | `anchor_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `motion_anchor_frames` | `COMBO` | 下拉选项 |
| 必填 | `identity_anchor_frames` | `INT` | 0 ～ 240 |
| 输出 1 | `temporal_split_param` | `H3_TEMPORAL_PARAM_V10` | — |

<a name="node-4"></a>

### Minimax H3 Latent Upscaler (2D)

工作流标识 `MinimaxH3LatentUpscalerNode2D`　·　菜单 `video/MinimaxH3`

![Minimax H3 Latent Upscaler (2D) · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 1.0 ～ 4.0 |
| 必填 | `device` | `COMBO` | `cuda` / `cpu` |
| 必填 | `precision` | `COMBO` | `fp32` / `fp16` / `bf16` |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-5"></a>

### Minimax H3 Latent Upscaler (3D)

工作流标识 `MinimaxH3LatentUpscaler3D`　·　菜单 `video/MinimaxH3`

![Minimax H3 Latent Upscaler (3D) · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `*` | 通配类型 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| 必填 | `align` | `INT` | 1 ～ 512 |
| 必填 | `enable_temporal_chunking` | `BOOLEAN` | 布尔值 |
| 必填 | `force_unload` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 输出 1 | `latent` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)

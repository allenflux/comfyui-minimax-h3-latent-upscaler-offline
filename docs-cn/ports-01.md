# Comfyui\_Minimax\_h3\_latent\_Upscaler · 接线图册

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

```mermaid
flowchart LR
    N["MMH3 Spatial Split Params"]
    A["tile_width · INT<br/>tile_height · INT<br/>overlap_ratio · FLOAT<br/>fade_ratio · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["spatial_split_param · H3_SPATIAL_PARAM_V10<br/>grid_preview · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["MMH3 Split Upscale"]
    A["model · MODEL<br/>conditioning · CONDITIONING<br/>latent · LATENT<br/>noise · NOISE<br/>另有 5 项"] -->|必填| N
    B["negative · CONDITIONING<br/>temporal_split_param · H3_TEMPORAL_PARAM_V10<br/>spatial_split_param · H3_SPATIAL_PARAM_V10"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["MMH3 Temporal Split Params"]
    A["chunk_frames · INT<br/>temporal_overlap_frames · INT<br/>anchor_strength · FLOAT<br/>motion_anchor_frames · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["temporal_split_param · H3_TEMPORAL_PARAM_V10"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Minimax H3 Latent Upscaler (2D)"]
    A["latent · LATENT<br/>model_name · COMBO<br/>scale · FLOAT<br/>device · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Minimax H3 Latent Upscaler (3D)"]
    A["latent · *<br/>model_name · COMBO<br/>mode · COMFY_DYNAMICCOMBO_V3<br/>align · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["latent · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

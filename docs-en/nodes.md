# MiniMax H3 Latent Upscaler · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### latent/upscale/minimax

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MMH3 Spatial Split Params](ports-01.md#node-1) | `MMH3SpatialSplitParamsV10` | 6 / 0 | `H3_SPATIAL_PARAM_V10` · `STRING` |
| [MMH3 Split Upscale](ports-01.md#node-2) | `MMH3SplitUpscale` | 9 / 3 | `LATENT` |
| [MMH3 Temporal Split Params](ports-01.md#node-3) | `MMH3TemporalSplitParamsV10` | 5 / 0 | `H3_TEMPORAL_PARAM_V10` |

<a name="group-2"></a>

### video/MinimaxH3

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Minimax H3 Latent Upscaler (2D)](ports-01.md#node-4) | `MinimaxH3LatentUpscalerNode2D` | 5 / 0 | `LATENT` |
| [Minimax H3 Latent Upscaler (3D)](ports-01.md#node-5) | `MinimaxH3LatentUpscaler3D` | 8 / 0 | `*` |

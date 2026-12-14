<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="MiniMax H3 Latent Upscaler · 在潜空间分块放大高分辨率视频"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/066-h3-tile-plan.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

在潜空间放大 MiniMax H3 视频，支持二维与三维处理。长片段可按时间切分，高分辨率画面可按空间分块，并用重叠和渐变参数调节接缝。

## 使用示例

![输入视频潜变量 → 选择三维放大模型 → 开启时间分块处理 → 解码预览放大结果](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.6**　·　**5** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-minimax-h3-latent-upscaler-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **MMH3 Spatial Split Params**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MMH3 Spatial Split Params](docs-cn/ports-01.md#node-1) | `MMH3SpatialSplitParamsV10` | 6 / 0 | `H3_SPATIAL_PARAM_V10` · `STRING` |
| [MMH3 Split Upscale](docs-cn/ports-01.md#node-2) | `MMH3SplitUpscale` | 9 / 3 | `LATENT` |
| [MMH3 Temporal Split Params](docs-cn/ports-01.md#node-3) | `MMH3TemporalSplitParamsV10` | 5 / 0 | `H3_TEMPORAL_PARAM_V10` |
| [Minimax H3 Latent Upscaler (2D)](docs-cn/ports-01.md#node-4) | `MinimaxH3LatentUpscalerNode2D` | 5 / 0 | `LATENT` |
| [Minimax H3 Latent Upscaler (3D)](docs-cn/ports-01.md#node-5) | `MinimaxH3LatentUpscaler3D` | 8 / 0 | `*` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-minimax-h3-latent-upscaler-offline

Offline-ready, memory-guarded repackaging of [Comfyui_Minimax_h3_latent_Upscaler](https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`6` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `2` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>

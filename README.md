# MiniMax H3 Latent Upscaler

简体中文 · [English](README.en.md)

## 简介

在潜空间放大 MiniMax H3 视频，支持二维与三维处理。

**主要功能**

- 支持二维和三维潜空间放大模型
- 三维放大可按时间分块并选择计算精度
- 空间分块可调节重叠比例和接缝渐变范围

<a name="catalog"></a>

[查看全部 5 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>分段放大视频潜变量</summary>

在解码前放大视频潜变量。长片段可以沿时间轴分块，高分辨率画面可以按空间分块，再通过重叠范围和渐变比例调整拼接处。

相关节点　[Minimax H3 Latent Upscaler (3D)](docs-cn/ports-01.md#node-5)

![分段放大视频潜变量](docs-cn/art/workflow.svg)

![Minimax H3 Latent Upscaler (3D) 接线图](docs-cn/art/node-005.svg)

</details>

<details>
<summary>预览分块重叠范围</summary>

用 `0.25` 的重叠比例和 `0.5` 的渐变比例生成分块网格预览。

示例节点　[MMH3 Spatial Split Params](docs-cn/ports-01.md#node-1)

![预览分块重叠范围](docs-cn/art/node-001.svg)

</details>

## ComfyUI 工作流

[预览分块重叠范围 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/066-h3-tile-plan.json)

预览文本应包含 `320x256`。

[将视频潜变量放大到目标分辨率 · JSON](workflow_templates/minimax_h3_i2v_Latent%20Upscaler%20example%20workflow2.json) · [将参考图生成的视频放大到一百万像素 · JSON](workflow_templates/minimax_h3_r2v_Latent%20Upscaler%20example%20workflow3.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-minimax-h3-latent-upscaler-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Minimax H3 Latent Upscaler (3D)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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

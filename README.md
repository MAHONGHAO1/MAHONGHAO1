<p align="center">
  <a href="https://mahonghao1.github.io/">
    <img src="assets/banner.svg" width="100%" alt="MAHONGHAO — 本地开源工具与具身数据工程" />
  </a>
</p>

[![展示官网](https://img.shields.io/badge/site-mahonghao1.github.io-16181b.svg)](https://mahonghao1.github.io/)
[![RoboData PyPI](https://img.shields.io/pypi/v/robodata-workbench.svg?label=robodata-workbench)](https://pypi.org/project/robodata-workbench/)
[![RoboData CI](https://github.com/MAHONGHAO1/RoboData-Workbench/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/RoboData-Workbench/actions/workflows/tests.yml)
[![RoboCollect CI](https://github.com/MAHONGHAO1/RoboCollect-Station/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/RoboCollect-Station/actions/workflows/tests.yml)
[![Shared Workspace PyPI](https://img.shields.io/pypi/v/agent-shared-workspace.svg?label=agent-shared-workspace)](https://pypi.org/project/agent-shared-workspace/)
[![Shared Workspace CI](https://github.com/MAHONGHAO1/agent-shared-workspace/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/agent-shared-workspace/actions/workflows/tests.yml)

一线具身数据与多模态工程背景。平时写开源工具只盯着一类事：**那些看着不大、但天天坑掉半天时间的真麻烦**——比如几条带毛刺的机器人轨迹毁掉一整晚训练，或者同时开着三四个 Coding Agent 却互相失忆、反复踩同一个坑。

所有工具都坚持同一条底线：**跑在你自己电脑上、不偷偷改原文件、不绑任何云平台、好不好用先拿真实数据和互动页说话。**

- 互动展示官网（中 / EN，不用安装就能点着玩）：**[mahonghao1.github.io](https://mahonghao1.github.io/)**
- 联系与交流：`Mahonghao11@outlook.com`

---

## 正在维护的主力工具

### 1. [RoboData-Workbench](https://github.com/MAHONGHAO1/RoboData-Workbench) × [RoboCollect-Station](https://github.com/MAHONGHAO1/RoboCollect-Station)

**别等显卡跑了一整晚，才发现机器人数据里混了坏片。**

真机遥操每一条都是人戴着设备一条条采出来的。平时遇到 1 帧传感器毛刺、相机尾帧少 2 帧、或者镜头糊片，大多数脚本只能一刀切整条删掉；把两天采的 LeRobot 数据合一起还动不动炸时间戳。RoboData 跑在本地、绝不动源文件：

- **能救尽量不删，真测过比全删强**：在 PushT 上拿官方 LeRobot `DiffusionPolicy` 换 3 个种子重训，让 RoboData `v2.6.2` 自动修好留下来，比“有问题直接全删”**IoU 高 19.9 个百分点**（95% CI 13.9–25.8，3 种子 × 50 回合配对），高精度推到位（IoU `≥95%`）比例从 `18.7%` 提到 **`50.7%`**（略超全纯净数据上限 `48.7%`）；在 3D 双臂 ALOHA 上，20k 步成功率由 `32.7%` 提至 **`46.7%`**（`+14.0pp`，`p = 0.0015`），真机 SO-101 批次相对滞后对齐将动作区误差压至 **`4.68°`**（贴平纯净上限 `4.65°`），导出轨迹峰值加速度压低 57 倍。
- **上游配套采集端 [RoboCollect](https://github.com/MAHONGHAO1/RoboCollect-Station)**：四层可插拔边缘采集（8 项班前体检、MuJoCo 多臂多摄仿真），经 LeRobot 格式和双 MCP Server 直连 RoboData，一条指令跑通“采集 → 体检 → 修片 → 导出”。
- **不折腾你的训练环境**：纯 Python 只读直开 LeRobot v2/v3、HuggingFace、HDF5、RLDS（不用装 TensorFlow）、ROS 2 `.mcap` 和 ROS 1 `.bag`（不用装 ROS 1，录崩的残包也能救），9 个公开集都在半秒内打开。
- **开箱即用，给外包和标注员也能直接点**：内置 23 项物理与视觉检查、四元数 SLERP / 控制滞后对齐、零代码网页自定义规则、`recipe.json` 团队接力，以及 Windows / macOS 双击启动图标。

```bash
uv tool install "robodata-workbench[all]" && robodata open demo
```

[看交互展示页与 4 赛道实测（不用装也能点波形）](https://mahonghao1.github.io/robodata/) · [RoboData-Workbench 仓库](https://github.com/MAHONGHAO1/RoboData-Workbench) · [RoboCollect-Station 仓库](https://github.com/MAHONGHAO1/RoboCollect-Station) · [PyPI](https://pypi.org/project/robodata-workbench/)

---

### 2. [agent-shared-workspace](https://github.com/MAHONGHAO1/agent-shared-workspace)

**同时用几个 Coding Agent，别让它们各记各的、同一个坑踩三遍。**

只要你在同一台电脑上混用 Codex、Claude Code、Antigravity、Cursor 或 DeepSeek Harness，很快就会发现昨天刚定位完的问题，换个 Agent 又从头踩一遍；真上向量数据库又变成黑盒，召回错了连改都没法改。

这个工具用最朴素、透明的做法解决它：**所有长期记忆就是本地仓库里几份人能直接看懂、直接改的 Markdown，所有 Agent 通过同一个零依赖 CLI / MCP 读写，Git 负责留痕与回滚。**

- **多 Agent 并发写不撕文件**：仅用 Python 标准库自带跨进程文件锁（Windows `msvcrt` / Linux & macOS `fcntl`），8 进程并发压测编号连续无冲突。
- **记忆不发臭、不乱污染**：未确认的发现先进 `inbox` 收件箱，你点头后再提升成正式 `EXP-XXX` 踩坑条目；内置零缓存内存 BM25 + 中英同义词搜索与 `exp recommend`，还有 `brief`（给 Agent 省 Token 的冷启动包）和 `digest`（给人看的总览）双视图。
- **四端一行接入**：支持 `uvx` MCP Server、`npx skills add`、Claude Code 插件与 `SessionStart`/`Stop` Hooks，以及 DeepSeek Harness。

```bash
uv tool install agent-shared-workspace && agent-workspace init --lang zh
```

[看交互展示页（点按体验多 Agent 接力与文件锁）](https://mahonghao1.github.io/workspace/) · [GitHub 仓库](https://github.com/MAHONGHAO1/agent-shared-workspace) · [PyPI](https://pypi.org/project/agent-shared-workspace/)

---

### 早期实验归档

- **[Fund Lens](https://github.com/MAHONGHAO1/Fund-Lens)** (`v0.6.2` · [静态演示](https://mahonghao1.github.io/demo/))：在写 RoboData 之前做的数据溯源练手项目：逐只标出每个净值来自实时接口、回退源还是冻结快照，连同数据日期一起展示；收益与回撤全部由 Python 确定性计算，历史不够的指标单独标出。纯本地离线样例。

---

## 最近更新

<!-- RECENT_UPDATES:START -->
- 2026-12-16 · [RoboData-Workbench v2.6.2](https://github.com/MAHONGHAO1/RoboData-Workbench/releases/tag/v2.6.2) — RoboData Studio v2.6.2
- 2026-12-16 · [RoboData-Workbench v2.6.1](https://github.com/MAHONGHAO1/RoboData-Workbench/releases/tag/v2.6.1) — RoboData Studio v2.6.1
- 2026-12-21 · `RoboData-Workbench` · [docs(visuals): replace folded v2.4.4 bar charts with unified v2.6.2 multi-chart …](https://github.com/MAHONGHAO1/RoboData-Workbench/commit/bca34f8411fd08b90974c3ff162ebc5196b884c5)
- 2026-12-16 · `RoboData-Workbench` · [docs(benchmarks): sync complete 4-tier v2.6.2 3-seed & 2x2 orthogonal ablation r…](https://github.com/MAHONGHAO1/RoboData-Workbench/commit/6e253ba38440c8c82da8b8918c1f5443a3d74cc8)
- 2026-12-16 · [RoboCollect-Station v0.4.1](https://github.com/MAHONGHAO1/RoboCollect-Station/releases/tag/v0.4.1) — RoboCollect Station v0.4.1
- 2026-12-15 · [RoboCollect-Station v0.4.0](https://github.com/MAHONGHAO1/RoboCollect-Station/releases/tag/v0.4.0) — RoboCollect Station v0.4.0 — 3-Robot MuJoCo CAD & 3D Dark Workstation
- 2026-12-16 · `RoboCollect-Station` · [docs: point downstream sister links to RoboData-Workbench](https://github.com/MAHONGHAO1/RoboCollect-Station/commit/c5162f717a26e0145ccf0d9f847d5a51fbd14218)
- 2026-12-16 · `RoboCollect-Station` · [docs: lead with strengths and measured results; replace defensive boundary secti…](https://github.com/MAHONGHAO1/RoboCollect-Station/commit/cf2896ffae3f1e7dc5af6332b59534887ed1e84f)
- 2026-12-14 · [agent-shared-workspace v0.4.1](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.4.1) — What's New in v0.4.1
- 2026-12-12 · [agent-shared-workspace v0.4.0](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.4.0) — What's New in v0.4.0
- 2026-12-16 · `agent-shared-workspace` · [docs: lead with strengths and measured results; replace defensive boundary secti…](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/78b6b26e6c4ae70864c6e89b8ab11577852a5c54)
- 2026-12-14 · `agent-shared-workspace` · [feat(v0.4.1): dual-mode compact handoffs, dual-table EXP guard, and status filte…](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/186285e77f9d327e0f8ee3940f78fd4f56442318)

（2026-12-22 07:38 UTC 自动刷新；刷新脚本 `scripts/update_recent.py`）
<!-- RECENT_UPDATES:END -->

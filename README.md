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

一线具身数据与多模态工程背景。平时维护的开源工具聚焦两类高频工程问题：训练前清理和预标注机器人轨迹，以及让多个 Coding Agent 共享可读可改的纯文本记忆。

全部工具在本地运行，默认只读打开源文件，输出保持开放标准格式，关键结论以实测数据和可复现实验支撑。

- 互动展示官网（中 / EN，不用安装就能点着玩）：**[mahonghao1.github.io](https://mahonghao1.github.io/)**
- 联系与交流：`Mahonghao11@outlook.com`

---

## 正在维护的主力工具

### 1. [RoboData-Workbench](https://github.com/MAHONGHAO1/RoboData-Workbench) × [RoboCollect-Station](https://github.com/MAHONGHAO1/RoboCollect-Station)

**别等显卡跑了一整晚，才发现机器人数据里混了坏片。**

真机遥操每一条都需要人工在实体硬件上采集。遇上单帧毛刺、尾帧缺失或轻微失焦时，简单脚本往往整条丢弃，多天数据合并也容易触发时间戳错误。RoboData 在本地只读打开目录并完成修复与预标注：

- **策略闭环实测**：PushT 上自动修复比直接全删 IoU 高 **19.9 pp**，高精度推到位比例从 `18.7%` 升至 **`50.7%`**；3D 双臂 ALOHA 成功率由 `32.7%` 提至 **`46.7%`**，真机 SO-101 动作区误差压至 **`4.68°`**，接近纯净上限 `4.65°`。完整配对检验与分种子统计见 [实验附录](https://github.com/MAHONGHAO1/RoboData-Workbench/blob/main/docs/BENCHMARKS_CLOUD.md)。
- **4×4 Block-QA 与 3×3 VLM 预标注**：纯 NumPy 视觉质检在 945 条全帧序列上取得 **`97.90%`** 序列 AUC 与 **`99.19%`** 帧级 AUC，随机干扰坏格率由 `14.25%` 降至 **`0.83%`**；运动拐点采样搭配 CPU 谷值分工在 ~577 Token 下达到 **`78.70%`** 对齐边界命中率。
- **上游采集端 [RoboCollect](https://github.com/MAHONGHAO1/RoboCollect-Station)**：四层可插拔边缘采集，通过 LeRobot 格式和双 MCP Server 直连 RoboData，跑通「采集 → 体检 → 修片 → 预标注 → 导出」。
- **6 格式纯 Python 只读**：直开 LeRobot v2/v3、HuggingFace、HDF5、RLDS、ROS 2 `.mcap` 与 ROS 1 `.bag`，9 个公开集均在半秒内加载，配套 23 项物理视觉规则、零代码 JSON 规则与 `recipe.json` 团队接力。

```bash
uv tool install "robodata-workbench[all]" && robodata open demo
```

[看交互展示页与 7 赛道实测（不用装也能点波形）](https://mahonghao1.github.io/robodata/) · [RoboData-Workbench 仓库](https://github.com/MAHONGHAO1/RoboData-Workbench) · [RoboData 更新日志](https://github.com/MAHONGHAO1/RoboData-Workbench/blob/main/CHANGELOG.md) · [RoboCollect-Station 仓库](https://github.com/MAHONGHAO1/RoboCollect-Station) · [RoboCollect 更新日志](https://github.com/MAHONGHAO1/RoboCollect-Station/blob/main/CHANGELOG.md) · [PyPI](https://pypi.org/project/robodata-workbench/)

---

### 2. [agent-shared-workspace](https://github.com/MAHONGHAO1/agent-shared-workspace)

**同时用几个 Coding Agent，别让它们各记各的、同一个坑踩三遍。**

只要你在同一台电脑上混用 Codex、Claude Code、Antigravity、Cursor 或 DeepSeek Harness，很快就会发现昨天刚定位完的问题，换个 Agent 又从头踩一遍；真上向量数据库又变成黑盒，召回错了连改都没法改。

这个工具用最朴素、透明的做法解决它：**所有长期记忆就是本地仓库里几份人能直接看懂、直接改的 Markdown，所有 Agent 通过同一个零依赖 CLI / MCP 读写，Git 负责留痕与回滚。**

- **并发写入安全**：仅用 Python 标准库自带跨进程文件锁，兼容 Windows `msvcrt` 与 Unix `fcntl`，8 进程并发压测编号连续无冲突。
- **两阶段收件箱管理**：Agent 新发现的经验先落 `inbox`，人工确认后再提升为正式 `EXP-XXX`；内置零缓存内存 BM25 与中英同义词检索，提供面向 Agent 的 `brief` 与面向人类的 `digest` 双视图。
- **四端一行接入**：支持 `uvx` MCP Server、`npx skills add`、Claude Code 插件与 `SessionStart`/`Stop` Hooks，以及 DeepSeek Harness。

```bash
uv tool install agent-shared-workspace && agent-workspace init --lang zh
```

[看交互展示页（点按体验多 Agent 接力与文件锁）](https://mahonghao1.github.io/workspace/) · [GitHub 仓库](https://github.com/MAHONGHAO1/agent-shared-workspace) · [更新日志](https://github.com/MAHONGHAO1/agent-shared-workspace/blob/main/CHANGELOG.md) · [PyPI](https://pypi.org/project/agent-shared-workspace/)

---

### 早期实验归档

- **[Fund Lens](https://github.com/MAHONGHAO1/Fund-Lens)** (`v0.6.2` · [静态演示](https://mahonghao1.github.io/demo/))：在写 RoboData 之前做的数据溯源练手项目：逐只标出每个净值来自实时接口、回退源还是冻结快照，连同数据日期一起展示；收益与回撤全部由 Python 确定性计算，历史不够的指标单独标出。纯本地离线样例。

---

## 最近更新

<!-- RECENT_UPDATES:START -->
- 2026-12-16 · [RoboData-Workbench v2.6.2](https://github.com/MAHONGHAO1/RoboData-Workbench/releases/tag/v2.6.2) — RoboData Studio v2.6.2
- 2026-12-16 · [RoboData-Workbench v2.6.1](https://github.com/MAHONGHAO1/RoboData-Workbench/releases/tag/v2.6.1) — RoboData Studio v2.6.1
- 2026-12-16 · `RoboData-Workbench` · [docs: align repository URLs to RoboData-Workbench and bump Colab notebooks to v2…](https://github.com/MAHONGHAO1/RoboData-Workbench/commit/44a06fdfe07ce3f8f3916a3cb236babc74ddacc7)
- 2026-12-16 · `RoboData-Workbench` · [release(v2.6.2): 50Hz bimanual motion-weighted lag detection & cohort-relative e…](https://github.com/MAHONGHAO1/RoboData-Workbench/commit/7a148ad5eefc82b60159f6acbfce5073b24bcea6)
- 2026-12-16 · [RoboCollect-Station v0.4.1](https://github.com/MAHONGHAO1/RoboCollect-Station/releases/tag/v0.4.1) — RoboCollect Station v0.4.1
- 2026-12-15 · [RoboCollect-Station v0.4.0](https://github.com/MAHONGHAO1/RoboCollect-Station/releases/tag/v0.4.0) — RoboCollect Station v0.4.0 — 3-Robot MuJoCo CAD & 3D Dark Workstation
- 2026-12-16 · `RoboCollect-Station` · [docs: point downstream sister links to RoboData-Workbench](https://github.com/MAHONGHAO1/RoboCollect-Station/commit/c5162f717a26e0145ccf0d9f847d5a51fbd14218)
- 2026-12-16 · `RoboCollect-Station` · [docs: lead with strengths and measured results; replace defensive boundary secti…](https://github.com/MAHONGHAO1/RoboCollect-Station/commit/cf2896ffae3f1e7dc5af6332b59534887ed1e84f)
- 2026-12-14 · [agent-shared-workspace v0.4.1](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.4.1) — What's New in v0.4.1
- 2026-12-12 · [agent-shared-workspace v0.4.0](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.4.0) — What's New in v0.4.0
- 2026-12-16 · `agent-shared-workspace` · [docs: lead with strengths and measured results; replace defensive boundary secti…](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/78b6b26e6c4ae70864c6e89b8ab11577852a5c54)
- 2026-12-14 · `agent-shared-workspace` · [feat(v0.4.1): dual-mode compact handoffs, dual-table EXP guard, and status filte…](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/186285e77f9d327e0f8ee3940f78fd4f56442318)

（2026-12-16 10:14 UTC 自动刷新；刷新脚本 `scripts/update_recent.py`）
<!-- RECENT_UPDATES:END -->

<p align="center">
  <a href="https://mahonghao1.github.io/">
    <img src="assets/banner.svg" width="100%" alt="麻洪豪 · 具身智能数据工程" />
  </a>
</p>

[![portfolio](https://img.shields.io/badge/portfolio-mahonghao1.github.io-16181b.svg)](https://mahonghao1.github.io/) [![RoboData CI](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/actions/workflows/tests.yml) [![RoboData PyPI](https://img.shields.io/pypi/v/robodata-workbench.svg?label=robodata-workbench)](https://pypi.org/project/robodata-workbench/) [![Agent Workspace CI](https://github.com/MAHONGHAO1/agent-shared-workspace/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/agent-shared-workspace/actions/workflows/tests.yml) [![PyPI](https://img.shields.io/pypi/v/agent-shared-workspace.svg?label=agent-shared-workspace)](https://pypi.org/project/agent-shared-workspace/)

目前在 **擎仓机器人（Quic Robot）** 担任具身数据算法工程师，负责真机数采平台、数据质量门禁与上传对账链路。

- **个人主页与门禁交互演示**：[mahonghao1.github.io](https://mahonghao1.github.io/)（支持中 / EN 切换）· [RoboData 深度页](https://mahonghao1.github.io/robodata/)
- **联系邮箱**：Mahonghao11@outlook.com

---

## 公开项目

### [RoboData](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform) · v0.19.1（具身数据质检旗舰）

面向机器人演示数据的交付前质检门禁、LeRobot 转换器与本地工作台。

- **轻量 CLI 内核 + 直连 HuggingFace**：无 Web 框架强制依赖，已发布至 [PyPI](https://pypi.org/project/robodata-workbench/)（`pip install robodata-workbench`），支持 `robodata check --hf-repo <owner/repo>` 一键拉取抽检与 GitHub Action 门禁接入（JUnit / SARIF 退出码），可选 `[web]` 启用 React + FastAPI 本地工作台。
- **13 条确定性判据 + 8/8 反例集**：覆盖表格结构、采样时钟、多相机视频解码与 PTS 对齐，以及真机物理信号检测（`signal_non_static` 整段死锁空录、`signal_step_spike` 单帧孤立毛刺回跳）；转换产物经官方 LeRobot 离线加载、DataLoader 批读取与 SHA-256 校验。
- **公开数据集实测与毛刺捕获**：对 HuggingFace 官方与社区共 **9 个公开 LeRobot v3.0 数据集（389 条 Episode / 84,566 帧，7 种构型）** 端到端实测：全部 329 条机械臂轨迹 0 误报，并在社区灵巧手触觉集中真实抓出 **3 处单帧传感器跳变毛刺**（详情见 [CASE_STUDY.md](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/blob/main/docs/CASE_STUDY.md)）。

### [agent-shared-workspace](https://github.com/MAHONGHAO1/agent-shared-workspace) · v0.2.1（多 Agent 共享记忆插件）

给多个 Coding Agent（Codex / Claude Code / Antigravity / Cursor）共用的一套纯文本共享记忆层：Markdown 单一真相源 + 零外部依赖 CLI（`fcntl` / `msvcrt` 跨进程排他锁）+ MCP stdio Server + Claude 插件 / `npx skills` 四端安装，已发布到 [PyPI](https://pypi.org/project/agent-shared-workspace/)。

> 早期个人数据溯源练手项目见 [Fund Lens](https://github.com/MAHONGHAO1/AI-Fund-Management-Platform)（本地基金净值来源追踪实验）。

---

## 内部系统（经许可脱敏展示）

- **[QuicStation 数据采集端](https://mahonghao1.github.io/#platforms) · v0.4.2**：真机数采工作站控制端，QRDF / LeRobot 双格式并行录制、三相机适配、深度流分段有界缓冲与上传审核联动。
- **[QuicStudio 数据管理端](https://mahonghao1.github.io/#platforms)**：采集任务、标注治理与数据入库控制台，与采集端共用统一批次 / Episode 口径。

---

## 经历

| 时间 | 公司 | 岗位 |
| --- | --- | --- |
| 2026.10 – 至今 | 擎仓机器人 Quic Robot | 具身数据算法工程师（算法研究员方向） |
| 2026.06 – 2026.10 | 光轮智能 Lightwheel | 数据交付工程师（实习） |
| 2026.01 – 2026.06 | 中国电信人工智能研究院 TeleAI | 具身智能数据工程（实习） |
| 2025.07 – 2026.01 | 商汤科技 SenseTime | 智能车舱数据工程（实习） |

## 技术栈与荣誉

- **数据与具身工程**：多模态采集/清洗/质检/标注、LeRobot v2.0–v3.0 / HDF5 / QRDF 格式转换、ROS1/2、Python、C/C++、Linux、SQL
- **应用与工程化**：React、TypeScript、FastAPI、Uvicorn、`uv`、Vitest、Playwright、Docker、GitHub Actions
- **荣誉与专利**：中国国际「互联网+」国家级铜奖 · 全国无人系统应用大赛国家级三等奖 · 「西门子杯」省部级三等奖 · 知行杯省部级三等奖 · 实用新型专利《一种机器人快速升降定位装置》第一发明人

## In English

2027 Robotics Engineering undergraduate at Shanghai Institute of Technology; currently working on embodied data pipelines at Quic Robot. I build pre-delivery quality gates and tooling for robot demonstration datasets—most notably [RoboData](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform) (LeRobot v2/v3 quality gate & converter) and [agent-shared-workspace](https://github.com/MAHONGHAO1/agent-shared-workspace) (zero-dep multi-agent memory CLI/MCP on PyPI).

---

## 最近改动

<!-- RECENT_UPDATES:START -->
- 2026-12-06 · [Embodied-AI-Data-Processing-Platform v0.19.1](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/releases/tag/v0.19.1) — v0.19.1 — PyPI Runtime Isolation, HF Hub & Signal Hardening, UI/Doc Fixes
- 2026-12-05 · [Embodied-AI-Data-Processing-Platform v0.19.0](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/releases/tag/v0.19.0) — v0.19.0 — HuggingFace Direct Check & Physical Signal Rules
- 2026-12-06 · `Embodied-AI-Data-Processing-Platform` · [fix(v0.19.1): isolate PyPI runtime paths, harden HF Hub & signal rules, fix web/…](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/commit/eaf9f96cd8d9947f9e6880df0c75b841825e80f8)
- 2026-12-05 · `Embodied-AI-Data-Processing-Platform` · [fix(fixtures): anchor root /data/ in .gitignore and track v0.19.0 fixture parque…](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/commit/624b7100fbe05b650b1f170af9884e75f0e1c75a)
- 2026-12-06 · [agent-shared-workspace v0.2.1](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.2.1) — v0.2.1 — Binary UTF-8/Dual-Framing MCP, Scoped Git Lock Safety & Atomic Writes
- 2026-12-04 · [agent-shared-workspace v0.2.0](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.2.0) — What's New in v0.2.0
- 2026-12-06 · `agent-shared-workspace` · [release: v0.2.1 — harden MCP UTF-8/dual-framing, scoped Git lock safety, atomic …](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/5adaa8771cb4a13b816ed3418d242b8522b992a2)
- 2026-12-04 · `agent-shared-workspace` · [ci: add PyPI Trusted Publishing workflow](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/4ddc5a01cf287218ad9b15cb40514c0f586849e3)

（2026-12-06 02:20 UTC 自动刷新；刷新脚本 `scripts/update_recent.py`）
<!-- RECENT_UPDATES:END -->

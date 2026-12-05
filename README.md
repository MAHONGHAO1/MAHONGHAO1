# 麻洪豪 · Mahonghao

**具身智能数据工程 · 2027 届 · 上海应用技术大学 机器人工程**

[![portfolio](https://img.shields.io/badge/portfolio-mahonghao1.github.io-1677ff.svg)](https://mahonghao1.github.io/) [![RoboData CI](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/actions/workflows/tests.yml) [![RoboData PyPI](https://img.shields.io/pypi/v/robodata-workbench.svg?label=robodata-workbench)](https://pypi.org/project/robodata-workbench/) [![Agent Workspace CI](https://github.com/MAHONGHAO1/agent-shared-workspace/actions/workflows/tests.yml/badge.svg)](https://github.com/MAHONGHAO1/agent-shared-workspace/actions/workflows/tests.yml) [![PyPI](https://img.shields.io/pypi/v/agent-shared-workspace.svg?label=agent-shared-workspace)](https://pypi.org/project/agent-shared-workspace/)

目前在擎仓机器人（Quic Robot）做具身数据算法工程师，负责真机数采平台、数据质量门禁与上传链路。主做机器人演示数据从录制落盘到训练取数之间这一段——把缺路、跳帧、`NaN` 和格式漂移拦在进入训练集群之前。

- **作品集与简历**：[mahonghao1.github.io](https://mahonghao1.github.io/)
- **联系**：Mahonghao11@outlook.com

---

## 公开项目

### [RoboData](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform) · v0.18.0（具身数据质检旗舰）

面向机器人演示数据的交付前质检门禁、LeRobot 转换器与本地工作台。

- **轻量 CLI 内核（Python 3.10–3.12）**：无 Web 框架强制依赖，已发布至 [PyPI](https://pypi.org/project/robodata-workbench/)（`pip install robodata-workbench`），支持 GitHub Action 一行接入（JUnit / SARIF 退出码门禁），可选 `[web]` 启用 React + FastAPI 本地可视化工作台。
- **11 条确定性判据 + 独立验包**：覆盖帧索引连续性、时间戳单调/间隔、多相机解码与 PTS 映射、数值有限性；转换后使用官方 LeRobot 离线加载、DataLoader 批读取与 SHA-256 校验。
- **公开数据集实测**：对 HuggingFace 官方与社区共 **9 个公开 LeRobot v3.0 数据集（389 条 Episode / 84,566 帧，覆盖 7 种构型）**端到端实测通过，全量视频解码总耗时 60.70 s（详情见 [CASE_STUDY.md](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/blob/main/docs/CASE_STUDY.md)），6 个回归反例 6/6 命中。
- **在线交互页**：[四路相机时间轴与交付演示](https://mahonghao1.github.io/robodata/)（纯静态，无需安装）。

### [agent-shared-workspace](https://github.com/MAHONGHAO1/agent-shared-workspace) · PyPI 工程工具

给多个 Coding Agent（Codex / Claude Code / Antigravity / Cursor）共用的一套纯文本共享记忆层：Markdown 单一真相源 + 零外部依赖 CLI（`fcntl` / `msvcrt` 跨进程排他锁）+ MCP stdio Server + Git 版本化，已发布到 [PyPI](https://pypi.org/project/agent-shared-workspace/)。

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
- 2026-12-04 · [Embodied-AI-Data-Processing-Platform v0.18.0](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/releases/tag/v0.18.0) — What's Changed
- 2026-11-22 · [Embodied-AI-Data-Processing-Platform v0.17.0](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/releases/tag/v0.17.0) — v0.17.0 · 交付门禁与可安装性
  - 2026-12-04 · [docs: add HuggingFace LeRobot v3.0 audit, prune docs, and release v0.18.0 README…](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/commit/c1d24526c170fa1150efdd221de1d04c0e68da1d)
  - 2026-12-04 · [refactor: modularize business package, split App.tsx, and prep PyPI wheel](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/commit/a3203b8fe9db10d75c4277bdffb086edd77a0e34)
- 2026-12-04 · [agent-shared-workspace v0.2.0](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.2.0) — What's New in v0.2.0
- 2026-11-22 · [agent-shared-workspace v0.1.0](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.1.0) — Agent Shared Workspace v0.1.0
  - 2026-12-04 · [ci: add PyPI Trusted Publishing workflow](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/4ddc5a01cf287218ad9b15cb40514c0f586849e3)
  - 2026-12-04 · [Merge pull request #2 from MAHONGHAO1/feat/v2-desktop-compat-inbox](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/b5e3ee8d864fda377012fe38e652b21556e731bb)

（2026-12-05 09:15 UTC 自动刷新；刷新脚本 `scripts/update_recent.py`）
<!-- RECENT_UPDATES:END -->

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

### [RoboData](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform) · v1.2.0（三端具身数据洗片、切子任务与安全合并工作台）

面向具身智能 / VLA / OpenPI 团队的全格式零拷贝数据体检仪、可视化剪辑切段台与 LeRobot v3.0 多批次安全合并工作台（**Windows / macOS Apple Silicon / Ubuntu 桌面与无头 SSH 服务器** 三端 CI 全绿验证）。

- **真痛点闭环与开箱体验（目录浏览 + 安全合并 + 切子任务 + PyAV 容错 + 自动 `stats.json`）**：支持 **LeRobot v2/v3**、**HuggingFace**、**HDF5** 与 **ROS 2 `.mcap`**（1,000 条 / 100,000 帧首屏 **1.43s**、内存仅 **+38.3 MB**、切集 **0.12 ms**）；内置可视化目录选择器（支持盘符/`~`/自动识别 LeRobot/HDF5/MCAP 徽标、`--host 0.0.0.0` 默认防隐私泄露）与最近打开历史；无头 SSH 自动打印 `ssh -L` 转发命令、端口占用自动顺延、Safari/旧浏览器 AV1 自动降级 PyAV 单帧流；新增 `robodata merge`（根治 LeRobot `#5576/#3177` `FrameTimestampError`）、`C` 键切分子任务与导出自动重算完整 `meta/stats.json`；已完成 **30/30 全按钮零 Mock 实机巡检与 16/16 前后端报错 1:1 核验**（详见 [UX_QA_REPORT_V120.md](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/blob/main/docs/UX_QA_REPORT_V120.md)），已发布至 [PyPI](https://pypi.org/project/robodata-workbench/)（`pip install "robodata-workbench[all]"`）。
- **闭环扩散策略清洗消融实证（RTX 3060 · 50-Seed PushT）**：在注入真实遥操故障的 `lerobot/pusht` 上，RoboData 两键自动洗片耗时 **6.81 秒**（零真值坏片捕获 **Precision 98.1% / F1 95.4%**，自动裁掉 2,800 发呆帧），相同 5,000 步预算下将闭环平均峰值覆盖率从 **12.5% → 58.8%（+46.3 pp，4.7×）**、成功率从 **0.0% → 14.0%**、动作抖动 Jerk 下降 **56%**（详见 [ABLATION_PUSHT.md](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/blob/main/docs/ABLATION_PUSHT.md)）。
- **9 个公开 HuggingFace LeRobot v3.0 数据集 17 项实测**：对 **389 条轨迹 / 84,566 帧**全量扫描，揭露 **83/389 条轨迹（21.3%）**存在可无损裁掉的首尾静止死区（如官方 `svla_so101_pickplace` 可省 13.8%），并自动检出社区集相机黑屏/冻帧与单帧触觉毛刺（详见 [PUBLIC_STUDIO_AUDIT.md](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/blob/main/docs/PUBLIC_STUDIO_AUDIT.md)）。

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
- 2026-12-06 · [Embodied-AI-Data-Processing-Platform v1.0.1](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/releases/tag/v1.0.1) — RoboData v1.0.1 · Wheel Frontend Bundling & 21 Red-Team Reliability Fixes
- 2026-12-06 · [Embodied-AI-Data-Processing-Platform v1.0.0](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/releases/tag/v1.0.0) — RoboData v1.0.0 · Zero-Copy Studio Workbench (LeRobot, HDF5, ROS 2 MCAP)
- 2026-12-06 · `Embodied-AI-Data-Processing-Platform` · [fix(build): hoist hatch artifacts to global \[tool.hatch.build\] so sdist and whee…](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/commit/1aac6272221ef8d2e04a5aaea42a91a123a4c225)
- 2026-12-06 · `Embodied-AI-Data-Processing-Platform` · [fix(studio): v1.0.1 resolve 21 red-team P0/P1/P2 findings and bundle frontend wh…](https://github.com/MAHONGHAO1/Embodied-AI-Data-Processing-Platform/commit/53059dcc18484b0a5058b3b701e2a71c6323f7e8)
- 2026-12-06 · [agent-shared-workspace v0.2.1](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.2.1) — v0.2.1 — Binary UTF-8/Dual-Framing MCP, Scoped Git Lock Safety & Atomic Writes
- 2026-12-04 · [agent-shared-workspace v0.2.0](https://github.com/MAHONGHAO1/agent-shared-workspace/releases/tag/v0.2.0) — What's New in v0.2.0
- 2026-12-06 · `agent-shared-workspace` · [release: v0.2.1 — harden MCP UTF-8/dual-framing, scoped Git lock safety, atomic …](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/5adaa8771cb4a13b816ed3418d242b8522b992a2)
- 2026-12-04 · `agent-shared-workspace` · [ci: add PyPI Trusted Publishing workflow](https://github.com/MAHONGHAO1/agent-shared-workspace/commit/4ddc5a01cf287218ad9b15cb40514c0f586849e3)

（2026-12-06 08:58 UTC 自动刷新；刷新脚本 `scripts/update_recent.py`）
<!-- RECENT_UPDATES:END -->

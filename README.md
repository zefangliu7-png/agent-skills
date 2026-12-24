# Agent Skills（独立原子仓库索引与过渡存档）

> **说明**：为实现“一个独立小点 = 一个专注 Skill 仓库”、方便按需拉取与单独版本迭代，本仓库内容已拆分为 **12 个单职责原子 Agent Skill 仓库**。目前首批 **9 个独立公开仓库** 已上线并通过 GitHub Actions CI；其余 3 个学术写作/实验报告/PDF 排版独立仓库本地已构建并通过全量测试与 SkillSpector 安全扫描，待 GitHub 建仓频控冷却后上线（过渡期间可先使用本仓库中的 [`skills/verifiable-tech-writing/`](./skills/verifiable-tech-writing/SKILL.md)）。

---

## 一、已上线的 9 个独立公开 Skill 仓库

### 1. 演示文稿与 PPT 生成（HTML + PPTX）

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`html-slide-deck`**](https://github.com/zefangliu7-png/html-slide-deck) | 单文件交互式 16:9 HTML 演示文稿 | 去 AI 味版式规范、HUD 导航控制、打印 PDF 兜底、[`html-deck-starter.html`](https://github.com/zefangliu7-png/html-slide-deck/blob/main/examples/html-deck-starter.html) 与 `verify_html_deck.py` |
| [**`html-to-animated-pptx`**](https://github.com/zefangliu7-png/html-to-animated-pptx) | HTML 转 4K 透明分层动效 PPTX | 透明层抓图流水线、Apple 风格减速入场 OOXML、演讲备注与零依赖 `pptx_ooxml_assembler.py` |
| [**`editable-pptx-craft`**](https://github.com/zefangliu7-png/editable-pptx-craft) | 原生可编辑 `python-pptx` 幻灯片 | 中英双语字体绑定（`a:latin` + `a:ea`）、等比插图模板 `editable-pptx-starter.py` 与 `verify_pptx_deck.py` |

### 2. 本地优先 AI 应用与 macOS 原生封装

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`e2ee-browser-sync`**](https://github.com/zefangliu7-png/e2ee-browser-sync) | 浏览器零知识端到端加密同步 | PBKDF2 + AES-GCM + `X-Revision` 乐观并发、Edge Worker 与 Node SQLite 同协议后端规范 |
| [**`resilient-llm-gateway`**](https://github.com/zefangliu7-png/resilient-llm-gateway) | 多模型 LLM 网关抗脆弱加固 | 官方白名单、防重定向 SSRF（`redirect: 'error'`）、大陆直连 CORS 与 HTTP 429 冷却策略 |
| [**`loopback-companion-server`**](https://github.com/zefangliu7-png/loopback-companion-server) | `127.0.0.1` 零依赖伴生服务 | `Host` 头防 DNS 重绑定、空闲零 CPU SSE 推送与敏感信息脱敏日志规范 |
| [**`swift-webview-macos-app`**](https://github.com/zefangliu7-png/swift-webview-macos-app) | `<2 MB` 原生 macOS Swift `WKWebView` 应用 | 仅限本地回环锁、悬浮 HUD、URL Scheme 唤起与轻量 `.app` 打包指南 |

### 3. 确定性工程制图与 SVG 质检

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`deterministic-svg-engine`**](https://github.com/zefangliu7-png/deterministic-svg-engine) | Spec 驱动确定性工程 SVG 引擎 | 学科硬路由、两遍自适应缩放、`tspan` 数学公式白晕与 1 轮闭环重试协议 |
| [**`svg-diagram-qa`**](https://github.com/zefangliu7-png/svg-diagram-qa) | SVG 卫生、安全与重叠质检 | 零依赖只读脚本 `check_svg_hygiene.py`（XSS 过滤、LaTeX 泄漏、viewBox 与变换感知标签碰撞检测） |

---

## 二、待 GitHub 建仓频控冷却后发布的 3 个独立仓库（过渡查阅入口）

以下 3 个细粒度 Skill 已在本地独立成仓并通过测试与安全扫描，将在 GitHub 建仓配额恢复后独立发布；当前可先查阅本仓库对应内容：

- `verifiable-citation-writing`（`SPEC` 口径驱动的可验证写作与引文/表格闭环校验）→ 暂见 [`skills/verifiable-tech-writing/`](./skills/verifiable-tech-writing/SKILL.md)
- `lab-report-safe-edit`（实验报告非破坏性定范围修订与有效数字零擅改校验）→ 暂见 [`skills/verifiable-tech-writing/`](./skills/verifiable-tech-writing/SKILL.md)
- `cjk-print-pdf-charts`（中文出版级 A4 `@page` PDF 与 300–400 DPI 科研图表）→ 暂见 [`skills/verifiable-tech-writing/references/print-pdf-and-cjk-charts.md`](./skills/verifiable-tech-writing/references/print-pdf-and-cjk-charts.md)

---

## 开源协议

本项目基于 [MIT License](LICENSE) 开源。

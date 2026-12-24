# Agent Skills（独立原子仓库总导航索引）

> **说明**：为实现“一个独立小点 = 一个专注 Skill 仓库”、方便按需拉取与单独版本迭代，全部实战技能已拆分为 **13 个单职责公开 Agent Skill 仓库**并全部上线（GitHub Actions CI 全通过）。每个独立仓库均包含根目录 `SKILL.md`、可复制模板或零依赖 Python 校验/服务脚本、单元测试与 MIT 开源协议。

---

## 全部 13 个独立公开 Agent Skill 仓库

### 一、演示文稿与 PPT 生成（HTML + PPTX）

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`html-slide-deck`**](https://github.com/zefangliu7-png/html-slide-deck) | 单文件交互式 16:9 HTML 演示文稿 | 去 AI 味版式规范、HUD 导航控制、打印 PDF 兜底、`html-deck-starter.html` 与 `verify_html_deck.py` |
| [**`html-to-animated-pptx`**](https://github.com/zefangliu7-png/html-to-animated-pptx) | HTML 转 4K 透明分层动效 PPTX | 透明层抓图流水线、Apple 风格减速入场 OOXML、演讲备注与零依赖 `pptx_ooxml_assembler.py` |
| [**`editable-pptx-craft`**](https://github.com/zefangliu7-png/editable-pptx-craft) | 原生可编辑 `python-pptx` 幻灯片 | 中英双语字体绑定（`a:latin` + `a:ea`）、等比插图模板 `editable-pptx-starter.py` 与 `verify_pptx_deck.py` |

### 二、多智能体桌面联动、本地优先 AI 与 macOS 原生封装

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`codex-desktop-bridge`**](https://github.com/zefangliu7-png/codex-desktop-bridge) | Antigravity ↔ macOS Codex 桌面端实时联动 | 零依赖 MCP 服务端 `codex_desktop_bridge_mcp.py`，基于官方 `codex app-server` RPC 与 `codex://threads/<id>` 深度链接 |
| [**`e2ee-browser-sync`**](https://github.com/zefangliu7-png/e2ee-browser-sync) | 浏览器零知识端到端加密同步 | PBKDF2 + AES-GCM + `X-Revision` 乐观并发、Edge Worker 与 Node SQLite 同协议后端规范 |
| [**`resilient-llm-gateway`**](https://github.com/zefangliu7-png/resilient-llm-gateway) | 多模型 LLM 网关抗脆弱加固 | 官方白名单、防重定向 SSRF（`redirect: 'error'`）、大陆直连 CORS 与 HTTP 429 冷却策略 |
| [**`loopback-companion-server`**](https://github.com/zefangliu7-png/loopback-companion-server) | `127.0.0.1` 零依赖伴生服务 | `Host` 头防 DNS 重绑定、空闲零 CPU SSE 推送与敏感信息脱敏日志规范 |
| [**`swift-webview-macos-app`**](https://github.com/zefangliu7-png/swift-webview-macos-app) | `<2 MB` 原生 macOS Swift `WKWebView` 应用 | 仅限本地回环锁、悬浮 HUD、URL Scheme 唤起与轻量 `.app` 打包指南 |

### 三、确定性工程制图与 SVG 质检

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`deterministic-svg-engine`**](https://github.com/zefangliu7-png/deterministic-svg-engine) | Spec 驱动确定性工程 SVG 引擎 | 学科硬路由、两遍自适应缩放、`tspan` 数学公式白晕与 1 轮闭环重试协议 |
| [**`svg-diagram-qa`**](https://github.com/zefangliu7-png/svg-diagram-qa) | SVG 卫生、安全与重叠质检 | 零依赖只读脚本 `check_svg_hygiene.py`（XSS 过滤、LaTeX 泄漏、viewBox 与变换感知标签碰撞检测） |

### 四、可验证学术写作、实验数据保护与高清排版

| 仓库 | 专注领域 | 核心产出与脚本 |
| :--- | :--- | :--- |
| [**`verifiable-citation-writing`**](https://github.com/zefangliu7-png/verifiable-citation-writing) | `SPEC` 口径驱动的可验证写作 | 四级证据标签体系与零依赖 `verify_markdown_report.py`（引文闭环、表格列数与口径校验） |
| [**`lab-report-safe-edit`**](https://github.com/zefangliu7-png/lab-report-safe-edit) | 实验报告非破坏性定范围修订 | 零擅改实验数据协议与零依赖 `verify_data_preservation.py`（`.docx`/`.md`/`.txt`/`.csv` 有效数字核验） |
| [**`cjk-print-pdf-charts`**](https://github.com/zefangliu7-png/cjk-print-pdf-charts) | 中文出版级 A4 PDF 与 300–400 DPI 科研图 | `@page` + KaTeX + SVG 精准打印分页与中英混排 Matplotlib 高清科研图表规范 |

---

## 开源协议

本项目基于 [MIT License](LICENSE) 开源。

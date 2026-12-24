# Agent Skills & Antigravity Plugins

[![CI](https://github.com/zefangliu7-png/agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/zefangliu7-png/agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

从真实软件工程、本地优先 AI 应用、理工科制图、可验证技术写作与双格式演示文稿（HTML + 4K 分层动效 PPTX）项目中提炼出的 **6 套独立可复用 Agent Skills** 与 **3 套零冲突 Antigravity Plugin 套件**。所有内置脚本均仅使用 Python 3 标准库，无网络请求、无第三方依赖。

---

## 架构总览（零冲突 MECE 编排）

本仓库同时提供两种消费形态，且由 GitHub Actions CI 强制校验字节级一致与零技能重名冲突：

- **`skills/`**：6 个独立单职责 Skill，适配标准 `skills/<name>/SKILL.md` 发现与按需选用。
- **`plugins/`**：3 个按真实工作流聚合的 Antigravity Plugin 套件（`1 + 2 + 3 = 6`，互不重叠，可同时全部启用），每个插件内置 `plugin.json`、高对比矢量 `assets/logo.svg` 与常驻规范 `rules/AGENTS.md`。

```text
agent-skills/
├── plugins/                              # 3 套零冲突 Antigravity Plugin 套件
│   ├── plugin-craft-kit/                 # [1] 插件与 Skill 锻造套件
│   ├── local-ai-app-kit/                 # [2] 本地优先 AI 与 macOS 原生封装套件
│   └── academic-craft-kit/               # [3] 学术写作、确定性制图与双格式 PPT 套件
├── skills/                               # 6 套独立 Skill（与 plugins 内严格同步）
│   ├── skill-plugin-forge/
│   ├── local-first-ai-gateway/
│   ├── macos-companion-app/
│   ├── verifiable-tech-writing/
│   ├── deterministic-svg-diagram/
│   └── slide-deck-craft/
├── scripts/sync_plugins.py               # 单向同步 skills/ → plugins/*/skills/
├── tests/test_all_skills.py              # 零依赖端到端测试与一致性门禁
└── .github/workflows/ci.yml              # GitHub Actions 持续集成
```

---

## 一、三大 Antigravity Plugin 套件

| Plugin 套件 | 定位 | 包含 Skills | 常驻规范与资源 |
| :--- | :--- | :--- | :--- |
| **[`plugin-craft-kit`](./plugins/plugin-craft-kit/)** | 插件与 Skill 锻造治理 | `skill-plugin-forge` | [`plugin.json`](./plugins/plugin-craft-kit/plugin.json) · [`AGENTS.md`](./plugins/plugin-craft-kit/rules/AGENTS.md) · [`logo.svg`](./plugins/plugin-craft-kit/assets/logo.svg) |
| **[`local-ai-app-kit`](./plugins/local-ai-app-kit/)** | 本地优先 AI 与 macOS 伴生应用 | `local-first-ai-gateway`、`macos-companion-app` | [`plugin.json`](./plugins/local-ai-app-kit/plugin.json) · [`AGENTS.md`](./plugins/local-ai-app-kit/rules/AGENTS.md) · [`logo.svg`](./plugins/local-ai-app-kit/assets/logo.svg) |
| **[`academic-craft-kit`](./plugins/academic-craft-kit/)** | 学术与工程表达全链路 | `verifiable-tech-writing`、`deterministic-svg-diagram`、`slide-deck-craft` | [`plugin.json`](./plugins/academic-craft-kit/plugin.json) · [`AGENTS.md`](./plugins/academic-craft-kit/rules/AGENTS.md) · [`logo.svg`](./plugins/academic-craft-kit/assets/logo.svg) |

---

## 二、六套独立 Skill 目录

| Skill | 所属套件 | 核心解决的问题 | 内置脚本与可复制模板 |
| :--- | :--- | :--- | :--- |
| **[`skill-plugin-forge`](./skills/skill-plugin-forge/SKILL.md)** | `plugin-craft-kit` | 从真实项目沉淀渐进式 Skill 与严格合法的 `plugin.json` 包，防范宽泛触发词与静态扫描隐患 | [`validate_skill.py`](./skills/skill-plugin-forge/scripts/validate_skill.py) · 2 份 `references/` |
| **[`local-first-ai-gateway`](./skills/local-first-ai-gateway/SKILL.md)** | `local-ai-app-kit` | 客户端 E2EE 同步、IndexedDB 非导出密钥库、大陆免 VPN 直连、SSRF/`redirect:'error'`/429 冷却与 Worker/Node SQLite 同协议后端 | 2 份 `references/` |
| **[`macos-companion-app`](./skills/macos-companion-app/SKILL.md)** | `local-ai-app-kit` | 零依赖 `127.0.0.1` 伴生服务（`Host` 防 DNS 重绑定 + 空闲停表 SSE + 脱敏）与 ~250 行原生 Swift `WKWebView` 轻量 `.app` | 2 份 `references/` |
| **[`verifiable-tech-writing`](./skills/verifiable-tech-writing/SKILL.md)** | `academic-craft-kit` | `SPEC` 唯一口径表、四级证据标签、实验数据零擅改铁律、引文闭环与表格核验、`@page` PDF 及高清中文 Matplotlib 图表 | [`verify_markdown_report.py`](./skills/verifiable-tech-writing/scripts/verify_markdown_report.py) · 2 份 `references/` |
| **[`deterministic-svg-diagram`](./skills/deterministic-svg-diagram/SKILL.md)** | `academic-craft-kit` | 用判别联合 Spec DSL + 学科硬路由 + 两遍自适应缩放 + 双向防错配校验替代大模型裸写 SVG 坐标 | [`check_svg_hygiene.py`](./skills/deterministic-svg-diagram/scripts/check_svg_hygiene.py) · 2 份 `references/` |
| **[`slide-deck-craft`](./skills/slide-deck-craft/SKILL.md)** | `academic-craft-kit` | 去 AI 味高审美 16:9 演示文稿：单文件交互 HTML 演示骨架 + 4K 透明分层抓图 + 零依赖 OOXML Apple 减速动效 PPTX + `python-pptx` 模板 | [`html-deck-starter.html`](./skills/slide-deck-craft/examples/html-deck-starter.html) · [`pptx-ooxml-assembler.py`](./skills/slide-deck-craft/examples/pptx-ooxml-assembler.py) · [`verify_deck.py`](./skills/slide-deck-craft/scripts/verify_deck.py) · 3 份 `references/` |

---

## 三、本地校验、同步与安全安装

```bash
# 运行完整自动化测试套件（校验 6 个 Skill、3 个 Plugin、字节同步一致性、SVG 卫生与端到端 PPTX 组装）
python3 -B -m unittest discover -s tests -v

# 单独校验全部 Skill 与 Plugin 结构规范
python3 -B skills/skill-plugin-forge/scripts/validate_skill.py skills/*/ plugins/*/ --format text

# 校验单个 HTML 演示文稿或 PPTX 文件
python3 -B skills/slide-deck-craft/scripts/verify_deck.py <deck.html|deck.pptx> --strict

# 修改 skills/ 内某个技能后，一键同步到对应 plugins/*/skills/
python3 -B scripts/sync_plugins.py
```

安装任何 Skill 或 Plugin 到本机 Agent 环境前，建议先固定提交号拉取到临时目录，使用静态安全扫描工具（如 SkillSpector `--no-llm --format json`）完成复核并校验目录 SHA-256 摘要后再按本机安全入口启用。

---

## 开源协议

本项目基于 [MIT License](LICENSE) 开源。

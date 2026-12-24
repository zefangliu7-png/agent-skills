# Local-First AI & macOS App Kit (`local-ai-app-kit`)

面向本地优先 AI 应用、跨设备零知识加密同步与轻量原生 macOS 桌面伴生程序的工程套件。

## 包含内容

- **Skills**：
  - [`local-first-ai-gateway`](./skills/local-first-ai-gateway/) — 客户端 E2EE 同步、IndexedDB 非导出密钥库、大陆免 VPN 直连、429 冷却与单实现双运行时后端
  - [`macos-companion-app`](./skills/macos-companion-app/) — 零依赖 `127.0.0.1` 伴生服务（含 DNS 重绑定防线与脱敏）+ 原生 Swift `WKWebView` 打包蓝图
- **常驻规范**：[`rules/AGENTS.md`](./rules/AGENTS.md)

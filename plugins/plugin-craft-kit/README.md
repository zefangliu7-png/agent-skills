# Plugin & Skill Craft Kit (`plugin-craft-kit`)

将真实软件项目中的工程经验沉淀为结构规范、渐进加载、静态安全扫描友好的 Agent Skill 与 Antigravity Plugin。

## 包含内容

- **Skill**：[`skill-plugin-forge`](./skills/skill-plugin-forge/)（附零依赖 [`validate_skill.py`](./skills/skill-plugin-forge/scripts/validate_skill.py) 及清单/安全参考）
- **常驻规范**：[`rules/AGENTS.md`](./rules/AGENTS.md)

## 适用场景

- 从已有项目代码与踩坑记录中提炼可复用 Skill
- 将强耦合的 Skill、Rule、Hook 打包为无命名冲突的 Antigravity Plugin
- 对现有 `SKILL.md`、`plugin.json` 做渐进披露重构与发布前质量/安全自检

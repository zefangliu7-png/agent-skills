# Plugin & Skill Authoring Guardrails

1. Keep `SKILL.md` concise (recommended <= 220 lines, hard cap 420 lines) and move long checklists, schemas, or templates into `references/` linked via relative Markdown paths.
2. Write sharp, third-person trigger `description` metadata with explicit non-goals; never use blanket trigger phrases that hijack unrelated prompts.
3. In `plugin.json`, use only allowlisted top-level fields, place native `hooks.json` directly at the plugin root, prefix MCP servers with `<plugin-name>-`, and keep `rules/AGENTS.md` plain Markdown without YAML frontmatter.
4. Keep bundled validation scripts strictly read-only using only the standard library (`ast.parse` instead of `compile`/`exec`, `python3 -B` to avoid `__pycache__`, zero hardcoded personal paths or secret-like literals).
5. Use bounded quality loops (at most 2 rework rounds with an independent read-only check) and require explicit user approval before installing, publishing, pushing, or enabling persistent background tasks.

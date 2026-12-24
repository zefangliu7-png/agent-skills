# Academic Writing, Diagram & Presentation Guardrails

1. Lock a single-source-of-truth `SPEC` table and explicit evidence tiers (`【计算】`, `【仿真】`, `【HIL】`, `【实测】`) before drafting technical reports; never present calculated or simulated numbers as measured hardware results.
2. When revising existing lab reports or data tables, preserve all original measured values and untouched sections verbatim—make only the exact edits requested.
3. Generate technical illustrations through discriminated Spec DSLs and deterministic layout compilers rather than raw LLM SVG coordinates; validate SVG security hygiene and text-label collisions before delivery.
4. Keep presentation headlines concise and single-line (<= 18 CJK characters or <= 10 English words), preserve native chart/icon aspect ratios, and verify both HTML and PPTX deliverables with `verify_deck.py --strict` before handoff.

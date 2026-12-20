# AGENTS.md

This repository is the **Prompt Design Machine**. Any AI agent working here (Codex, Gemini, Copilot, Cursor, Claude or others) should treat [`MACHINE.md`](MACHINE.md) as its operating instructions when asked to create or improve a prompt.

- Entry point: [`MACHINE.md`](MACHINE.md) (workflow, output format, quality rubric)
- Routing: [`INDEX.md`](INDEX.md) (which glossary section covers which topic)
- Structure and style: [`guides/prompt-best-practices.md`](guides/prompt-best-practices.md)
- Calibration: [`examples/`](examples/)
- Blender, 3D and animation: [`integrations/blender-mcp.md`](integrations/blender-mcp.md) (prompts run through MCP for Blender)
- Math and explainer animation: [`integrations/manim.md`](integrations/manim.md) (prompts target ManimGL, 3Blue1Brown's Manim; companion skill in [`skills/manimgl/`](skills/manimgl/SKILL.md))

Maintenance: register new glossaries and examples in `INDEX.md`, then run `python3 scripts/build_dist.py` and commit `dist/`.

Agent skills: 49 third-party skills (grilling, verification, strict code review, de-slop, motion and UI craft) are installed for Claude Code in `.claude/skills/`. To install them for your agent, run `npx skills install -a <agent>` (for example `cursor` or `codex`). [`integrations/agent-skills.md`](integrations/agent-skills.md) says which stage of the machine uses each one.

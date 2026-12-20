# CLAUDE.md

This repository is the **Prompt Design Machine**: it turns rough requests into expert-level prompts for other AI models.

When a user asks you to write, improve or design a prompt, or describes a task they want another AI to do, follow [`MACHINE.md`](MACHINE.md). Start with [`INDEX.md`](INDEX.md) to find the right glossary sections, and use [`guides/prompt-best-practices.md`](guides/prompt-best-practices.md) for structure.

When editing the repository itself:
- Keep glossary definitions in our own words; cite sources at the end of each file.
- Register any new glossary or example in `INDEX.md`.
- Rebuild the distributable copies with `python3 scripts/build_dist.py` and commit the `dist/` changes.
- Third-party agent skills live in `.claude/skills/` (pinned in `skills-lock.json`, licences in `THIRD_PARTY_NOTICES.md`). Do not edit them; add or update with `npx skills add` / `npx skills update`, and keep [`integrations/agent-skills.md`](integrations/agent-skills.md) in step.

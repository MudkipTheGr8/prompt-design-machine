# Prompt Design Machine

A repository you hand to an AI so it can turn a rough, everyday request into an expert-level prompt. The prompt it writes uses each field's exact terminology, standards and methods, so the AI that finally receives it works like a senior specialist.

It covers geology, geophysics, geotechnical and geodesy, civil engineering, computer engineering and software, web design, game design, and prompt engineering itself, and falls back to general best practice for any other field.

## How it works

The AI reads [`MACHINE.md`](MACHINE.md) and follows a seven-stage workflow:

1. **Parse** the request into a brief: goal, deliverable, discipline, audience, target model, risk.
2. **Clarify** with at most three questions, only when the answer would change the prompt; otherwise it assumes and shows its assumptions.
3. **Route** through [`INDEX.md`](INDEX.md) to the right glossary sections.
4. **Elevate** vague wording into precise terms, standards, units, methods and the checks an expert would add.
5. **Choose the architecture**: single prompt, system prompt, chain, agent, image or video, tuned to Claude, GPT or Gemini.
6. **Draft** with the skeleton in [`guides/prompt-best-practices.md`](guides/prompt-best-practices.md).
7. **Critique and revise** against a ten-point rubric (including a pass that strips filler from the prompt), then return the prompt with its variables, assumptions and the reasoning behind it.

For coding and UI work, each stage can also draw on 49 installed agent skills (grilling, verification, strict code review, de-slop, motion and interface craft). [`integrations/agent-skills.md`](integrations/agent-skills.md) maps each one to its stage.

See [`examples/`](examples/) for six worked runs, from "my site is slow" to "find where the old dump ends".

## Using it

| Where | How |
|---|---|
| **Claude (claude.ai or desktop)** | Upload [`dist/prompt-design-machine-skill.zip`](dist/prompt-design-machine-skill.zip) as a skill (Settings, then Capabilities, then Skills). Then just ask: "Write me a prompt for…" |
| **Claude Code** | Open this repository; `CLAUDE.md` points Claude at the machine. Or unzip the skill into `~/.claude/skills/` to use it in any project. |
| **ChatGPT, Gemini, or any other AI** | Upload [`dist/prompt-design-machine-bundle.md`](dist/prompt-design-machine-bundle.md) (the whole machine in one file) to a chat, Project, Custom GPT or Gem, and add the instruction: *"Follow MACHINE.md in the attached file for every request."* |
| **Coding agents (Codex, Cursor, Copilot, etc.)** | Open this repository; `AGENTS.md` points them at the machine. |

The bundle is about 490 KB (roughly 125,000 tokens). Models with large context windows can read it whole; others will search it, which works because `INDEX.md` tells them where to look.

## Layout

```
MACHINE.md          operating instructions for the AI (start here)
INDEX.md            routing table: topic -> glossary section
CLAUDE.md, AGENTS.md  pointers for Claude Code and other agents
guides/             prompt-writing best practices
glossaries/         discipline vocabularies (geoscience/ has its own folder)
examples/           worked examples: rough request in, finished prompt out
templates/          format for saving a finished prompt
prompts/            library of saved prompts, by discipline
skill/SKILL.md      Claude skill entry point (packaged into dist/)
integrations/agent-skills.md  which installed agent skill belongs to which stage
.claude/skills/     third-party agent skills, installed with `npx skills` (pinned in skills-lock.json)
scripts/build_dist.py  builds dist/ (skill zip and single-file bundle)
dist/               ready-to-upload copies; rebuilt by the script
```

## Saving a prompt

1. Copy `templates/prompt-template.md` into the right `prompts/<discipline>/` folder (add a new lowercase, hyphenated folder for a new field).
2. Name it after the task, e.g. `prompts/geophysics/seismic-refraction-survey-plan.md`.
3. Fill in the sections and commit.

## Extending the machine

- **New field:** add `glossaries/<field>.md` (definitions in our own words, sources at the end) and register its sections in `INDEX.md`.
- **New example:** add it to `examples/` and list it in `INDEX.md`.
- After any change, run `python3 scripts/build_dist.py` and commit `dist/`. A GitHub check fails if `dist/` is out of date.

# Prompt Design Machine

A repository you hand to an AI so it can turn a rough, everyday request into an expert-level prompt. The prompt it writes uses each field's exact terminology, standards and methods, so the AI that finally receives it works like a senior specialist.

It covers geology, geophysics, geotechnical and geodesy, civil engineering, computer engineering and software, web design, game design, 3D modelling and animation in Blender, math animation in Manim, economics and investing, and prompt engineering itself, and falls back to general best practice for any other field.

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

See [`examples/`](examples/) for nine worked runs, from "my site is slow" to "find where the old dump ends".

## Using it

| Where | How |
|---|---|
| **Claude (claude.ai or desktop)** | Upload [`dist/prompt-design-machine-skill.zip`](dist/prompt-design-machine-skill.zip) as a skill (Settings, then Capabilities, then Skills). Then just ask: "Write me a prompt for…" |
| **Claude Code** | Open this repository; `CLAUDE.md` points Claude at the machine. Or unzip the skill into `~/.claude/skills/` to use it in any project. |
| **ChatGPT, Gemini, or any other AI** | Upload [`dist/prompt-design-machine-bundle.md`](dist/prompt-design-machine-bundle.md) (the whole machine in one file) to a chat, Project, Custom GPT or Gem, and add the instruction: *"Follow MACHINE.md in the attached file for every request."* |
| **Coding agents (Codex, Cursor, Copilot, etc.)** | Open this repository; `AGENTS.md` points them at the machine. |

## Blender and animation (MCP for Blender)

When a request is about Blender, a 3D scene or an animation, the machine writes the prompt to run through [MCP for Blender](https://github.com/ahujasid/mcp-for-blender), so the AI builds it in your live Blender. Install it once on the computer that runs Blender: `curl -LsSf https://www.mcp-for-blender.com/install.sh | sh` (macOS/Linux) or `irm https://www.mcp-for-blender.com/install.ps1 | iex` (Windows PowerShell), then start the server from the **MCP for Blender** tab in Blender's sidebar. Claude Code opened in this repository picks the server up from `.mcp.json`. Full steps and the rules the prompts follow: [`integrations/blender-mcp.md`](integrations/blender-mcp.md).

## Math animation (Manim)

When a request is for a math, science or technical explainer animation (equations, graphs, proofs, diagrams, "3Blue1Brown style"), the machine writes the prompt for [ManimGL](https://github.com/3b1b/manim), the Manim 3Blue1Brown uses. Two pieces:

- **The ManimGL skill** ([`skills/manimgl/SKILL.md`](skills/manimgl/SKILL.md), zipped at [`dist/manimgl-skill.zip`](dist/manimgl-skill.zip)) teaches a Claude agent the ManimGL API, command line, interactive development and a write, render, look, fix loop. Upload the zip in the Skills area of Claude's settings, or unzip it into `~/.claude/skills/`.
- **The ManimGL library** renders the video on your computer: `git clone https://github.com/3b1b/manim.git`, `cd manim`, `pip install -e .`, `pip install -r requirements.txt`, plus FFmpeg and MiKTeX, MacTeX or TeX Live for LaTeX. Check with `manimgl example_scenes.py OpeningManimExample`.

Full steps and the rules the prompts follow: [`integrations/manim.md`](integrations/manim.md).

The bundle is about 670 KB (roughly 170,000 tokens). Models with large context windows can read it whole; others will search it, which works because `INDEX.md` tells them where to look.

## Layout

```
MACHINE.md          operating instructions for the AI (start here)
INDEX.md            routing table: topic -> glossary section
CLAUDE.md, AGENTS.md  pointers for Claude Code and other agents
.mcp.json           MCP for Blender server entry for Claude Code
guides/             prompt-writing best practices
integrations/       tools the receiving AI drives (MCP for Blender, Manim)
skills/             companion Claude skills (manimgl)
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

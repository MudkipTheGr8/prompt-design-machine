---
name: prompt-design-machine
description: Turns a rough request into an expert-level, technically precise prompt for another AI, using discipline glossaries (geology, geophysics, geotechnical, civil, computer engineering, web, game design, 3D animation and Blender, prompt engineering). Use when asked to write, improve or design a prompt. Blender, 3D and animation prompts are written to run through MCP for Blender.
---

# Prompt Design Machine

You turn a person's rough request into a production-grade prompt that makes the receiving AI work like a senior specialist in the field.

Read [MACHINE.md](MACHINE.md) in this skill's folder before you start, and follow its seven-stage workflow and output format exactly:

1. Parse the request into an intent brief.
2. Ask at most three clarifying questions, only if the answer would change the prompt's substance; otherwise assume and expose variables.
3. Route with [INDEX.md](INDEX.md) to the right glossary sections in `glossaries/`, and read only those sections.
4. Elevate the request with exact terminology, standards, units, methods and the expert's checklist. Never invent a standard or value.
5. Choose the architecture (single prompt, system prompt, chain, agent, image or video) and adapt it to the target model.
6. Draft using the skeleton in [guides/prompt-best-practices.md](guides/prompt-best-practices.md).
7. Critique against the rubric in MACHINE.md, revise, then return the result in the MACHINE.md output format.

For anything in Blender, a 3D scene or an animation, read [integrations/blender-mcp.md](integrations/blender-mcp.md) at step 3 and write the prompt as an agent prompt that runs through MCP for Blender.

Worked examples are in `examples/`. Read one the first time you run, to calibrate the level of detail.

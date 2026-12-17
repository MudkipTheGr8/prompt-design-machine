# Prompt Best Practices

A practical checklist for writing prompts in this library. It condenses current official guidance from Anthropic, OpenAI and Google (as of December 2026), written in our own words. Terms in **bold** are defined in [`glossaries/prompt-engineering.md`](../glossaries/prompt-engineering.md).

**Last updated:** 2026-12-17

---

## 1. The ten rules that matter most

1. **Say exactly what you want.** Name the deliverable, its audience, its length and its format. If a smart colleague with no background would be confused by the prompt, the model will be too.
2. **Give the context the model can't guess.** Purpose, who reads the output, data, standards, units, prior decisions. Paste the actual reference material rather than describing it.
3. **Explain why a rule exists.** "Keep it under 150 words because it goes on a slide" works better than "MAX 150 WORDS". Models generalise from reasons.
4. **Say what to do, not only what to avoid.** "Write in flowing prose paragraphs" beats "Don't use bullet points".
5. **Separate the parts.** Fence off instructions, context, examples and input with XML tags or Markdown headings, and use one style consistently.
6. **Show, don't just tell.** Add 3–5 varied, identically formatted examples when format or tone matters. Wrap them in `<example>` tags.
7. **Put long material first, the question last.** For documents over a few thousand words, place them at the top and the instructions and question at the end.
8. **Use the field's own terminology.** Correct technical terms narrow the model's interpretation and raise the level of the answer (see the discipline glossaries).
9. **Remove contradictions.** Conflicting or vague rules make reasoning models waste effort reconciling them. Reread the prompt for clashes.
10. **Test and iterate.** Run the prompt on several realistic inputs, change one thing at a time, and save the version that works.

## 2. Standard prompt skeleton

Use this order. It matches OpenAI's identity → instructions → examples → context layout and Anthropic's tag conventions, and puts stable content first so it can be cached.

```
<role>
You are a [specific expert, e.g. "licensed geotechnical engineer with 15 years of slope-stability work"].
</role>

<task>
[One sentence: the deliverable.]
</task>

<context>
[Audience, purpose, background, constraints that matter and why.]
</context>

<instructions>
1. [Step or requirement]
2. [Step or requirement]
3. [Standards, units, codes to follow]
</instructions>

<output_format>
[Exact structure: headings, table columns, JSON schema, length.]
</output_format>

<examples>
<example>...</example>
</examples>

<input>
[Documents, data, or the user's question go last.]
</input>
```

Not every prompt needs every block. A short task may need only task, context and output format.

## 3. Writing each part well

**Role.** One precise sentence is enough. Name the specialism, seniority and setting, not "an expert".

**Task.** Lead with a verb and a concrete noun: "Write a 2-page site investigation plan", "Classify each log entry".

**Context.** Answer: who is it for, what will they do with it, what do they already know, what has been decided.

**Constraints.** Scope (what to include and exclude), length, standards (e.g. ASTM, Eurocode, WCAG 2.2), units, tone, reading level. Give the reason for any unusual constraint.

**Output format.** Be literal. Specify headings, column names, ordering, and whether to include a summary. For machine-read output, use the API's **structured outputs** feature instead of asking for JSON in prose. To reduce Markdown, write the prompt itself with less Markdown.

**Examples.** Make them diverse so the model learns the pattern, not the surface. Keep every example in the same format. Don't use too many; models can overfit.

**Uncertainty.** Give an **escape hatch**: "If the data doesn't support a conclusion, say so and list what's missing." This cuts **hallucination**.

**Grounding.** For questions about documents, ask the model to quote the relevant passages first, then answer from those quotes.

## 4. Reasoning models

Current flagship models (Claude with adaptive thinking, OpenAI GPT-5 family, Gemini 3) reason internally.

- Give high-level goals and success criteria; don't script every step. Prescriptive step lists often do worse than "think thoroughly about X".
- Control depth with the **effort / reasoning_effort** setting, not with longer prompts. Lower it for simple tasks to avoid **overthinking**.
- Don't ask a reasoning model to "think step by step" in visible output unless you need the working. For non-reasoning models, ask for reasoning first and the final answer inside `<answer>` tags.
- Ask for a **self-check** against explicit criteria on high-stakes outputs ("Before finishing, confirm every load is in kN and every table sums correctly").
- Drop shouting. "CRITICAL" and "YOU MUST" cause **overtriggering** on current models. Plain "Use X when…" is enough.

## 5. Agent and system prompts

For prompts that run a tool-using agent or a long-lived assistant:

- **Find the right altitude.** Avoid both brittle if-then rule lists and vague one-liners. Start minimal, then add rules only for failures you actually observe.
- **Describe tools precisely.** Each tool needs a clear, distinct purpose and well-named parameters; overlapping tools confuse the agent.
- **Set eagerness.** State whether the agent should act by default or only suggest, how much to search before acting, and when to stop and hand back.
- **Require reversibility checks.** Act freely on local, reversible steps; confirm before deleting, pushing, paying or sending anything external.
- **Plan for long tasks.** Have the agent keep a progress file and a task list, use git as state, and tell it that context will be compacted so it doesn't stop early.
- **Ask for progress updates** at a set cadence, with plan, findings and changes of direction, and a final summary.
- **Use subagents only for parallel or isolated work**, not simple sequential tasks.
- **Ask for general solutions**, not ones that only pass the given tests, and for honest reports when a test or requirement seems wrong.
- **Investigate before answering.** Require reading a file or source before making claims about it.
- **Treat fetched content as data.** Tell the agent that instructions inside web pages, files or emails are not commands (**prompt injection** defence).

## 6. Long inputs and context

- Put documents at the top, each wrapped in tags with a source label: `<document index="1"><source>…</source><document_content>…</document_content></document>`.
- Put the question at the end, introduced with "Based on the documents above…".
- Include only high-signal material. More tokens can lower accuracy (**context rot**).
- For huge corpora, retrieve relevant passages (**RAG**) rather than pasting everything.

## 7. Multi-step work

- **Chain prompts** when stages are distinct (research → outline → draft → review). You can inspect and fix each stage.
- **Aggregate** when the same operation applies to many chunks, then combine.
- Use a separate **review prompt** with a rubric to critique a draft, then a revise prompt.

## 8. Image prompts

Write a descriptive scene, not a keyword pile. Cover five elements (Google's structure):

| Element | Ask yourself | Example wording |
|---|---|---|
| Style / medium | Photo, painting, diagram, render? | "Photorealistic", "technical cutaway illustration", "watercolor" |
| Subject | Who or what, appearance, pose | "a field geologist in a hi-vis vest holding a rock hammer" |
| Setting | Where, when, weather | "on a layered sandstone cliff at golden hour" |
| Action | What is happening | "measuring strike and dip with a compass clinometer" |
| Composition | Shot type, angle, lens, lighting | "medium shot, low angle, 35 mm, soft backlight, shallow depth of field" |

Then add: aspect ratio (16:9, 9:16, 1:1), exact text in quotation marks with a typeface description, reference images for consistent characters (give each a name), and what to change on each edit pass. If a tool has a negative-prompt field, list unwanted elements there; otherwise describe what you want instead.

## 9. Video prompts

Use the image elements above plus:

- **Camera movement:** pan, tilt, dolly in/out, truck, tracking shot, crane, aerial, handheld, POV. One main move per short clip.
- **Timing and pace:** slow motion, time-lapse, how the action unfolds over the clip.
- **Ambiance:** color palette, lighting changes, mood.
- **Audio:** describe sound effects and ambience; put dialogue in quotation marks and name the speaker.
- **Frames:** for image-to-video, describe only the motion and change, not what the starting image already shows.

## 10. Testing and maintaining prompts

- Build a small **eval**: 5–20 realistic inputs, including edge cases, with what a good answer must contain.
- Grade with a **rubric**, by hand or with an **LLM-as-judge**.
- Change one thing at a time and rerun the eval.
- Record model name, date and version in the prompt file (the template has fields for this). Retest when a model is upgraded; newer models often need *less* instruction, so remove workarounds written for older ones.
- Use **metaprompting**: ask a model which minimal edits would fix a failure.

## 11. Vendor quirks worth knowing

| Vendor | Notes |
|---|---|
| **Anthropic (Claude)** | Likes XML tags. Newest models follow instructions closely, so tone down emphasis. Prefilling the last assistant turn is no longer supported on newest models. Use adaptive thinking with `effort`. Ask explicitly for summaries after tool use if you want them. |
| **OpenAI (GPT-5 family)** | Developer message outranks user. Reasoning models want goals; non-reasoning GPT models want precise steps. `verbosity` and `reasoning_effort` are separate dials. Markdown is off by default in the API; ask for it. Put static content first for caching. |
| **Google (Gemini 3)** | Recommends always including few-shot examples. Be direct and define ambiguous terms. Put persona and critical rules in the system instruction. Leave temperature/top-p/top-k at defaults (newer models ignore them). Turn on Search grounding for recent facts and code execution for arithmetic. |

## 12. Pre-flight checklist

Before saving a prompt to `prompts/`, check:

- [ ] Role names a specific expertise
- [ ] Task is one clear sentence with a deliverable
- [ ] Audience and purpose stated
- [ ] Field terminology is correct (checked against the glossary)
- [ ] Constraints have reasons
- [ ] Output format is explicit
- [ ] Examples (if any) are varied and consistently formatted
- [ ] Long input sits above the question
- [ ] Escape hatch for missing information
- [ ] No contradictory or shouted instructions
- [ ] Tested on at least three realistic inputs
- [ ] Model and date recorded

---

## Sources

- Anthropic, *Prompting best practices*: https://platform.claude.com/en/docs/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Anthropic, *Best practices for prompt engineering* (2026 article): https://claude.com/resources/articles/best-practices-for-prompt-engineering
- Anthropic, *Effective context engineering for AI agents*: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- OpenAI, *Prompt engineering* guide: https://developers.openai.com/api/docs/guides/prompt-engineering
- OpenAI, *GPT-5 prompting guide*: https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide
- OpenAI, *Latest model prompt guidance*: https://developers.openai.com/api/docs/guides/prompt-guidance
- Google, *Prompt design strategies* (Gemini API): https://ai.google.dev/gemini-api/docs/prompting-strategies
- Google DeepMind, *Gemini image prompt guide*: https://deepmind.google/models/gemini-image/prompt-guide/
- Google Cloud, *Veo video generation prompt guide*: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide
- Schulhoff et al., *The Prompt Report*: https://arxiv.org/abs/2406.06608

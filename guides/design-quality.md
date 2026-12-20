# Frontend design quality: what to demand in UI prompts

Use this guide whenever a prompt asks an AI to design, build, review or improve a user interface. It turns "make it look good" into checks a receiving model can act on and verify. Most of it is distilled, in our own words, from the Impeccable design skill (see [`integrations/impeccable.md`](../integrations/impeccable.md)); when the receiving agent has Impeccable installed, name its commands instead of pasting these lists. For the underlying vocabulary (grids, tokens, contrast, type scale) see [`glossaries/web-design.md`](../glossaries/web-design.md) sections 3 to 7.

## 1. Write a design brief, not an adjective

A UI prompt is only as good as its brief. Give the receiving model:

| Field | What to state |
|---|---|
| **Audience and situation** | Who arrives, on what device, in what state of mind (a nurse on a night shift, a shopper on a phone in a queue). |
| **Primary outcome** | The one thing they must do or understand, and how success is measured. |
| **Surface mode** | Persuade, Operate, Read or Experience (section 2). |
| **What is uniquely true** | The fact about this product a competitor's template could not claim. Design around it. |
| **Real content** | Actual copy, data, images and their realistic minimum, typical and maximum sizes. No lorem ipsum. |
| **States** | First-run, empty, loading, error, success, permission denied, overflowing content, expert use. |
| **Fixed points** | Brand fonts, colours, voice, components that must not change. These override the model's taste. |
| **Scope** | Refinement (keep identity, change only the named part) or redesign (keep content and function, replace the look). |
| **Constraints** | Stack, WCAG level, browsers, locales and text direction, performance budget. |
| **Anti-goals** | What would make it feel wrong even if it looked polished. |

## 2. Match ambition to the surface

| Mode | Visitor | Ask for |
|---|---|---|
| **Persuade** | decides and acts (landing, pricing, marketing) | a committed visual idea built around one focal moment, real imagery, a distinct point of view |
| **Operate** | completes a task (apps, dashboards, tools) | precision and restraint: scanable density, consistent patterns, familiar controls, keyboard paths |
| **Read** | understands something (docs, articles) | structure for comprehension: clear heading hierarchy, comfortable measure, one reading path |
| **Experience** | is inside the work (portfolio, gallery) | the work leads; navigation and chrome step back |

Choose light or dark from where and how the product is used (ambient light, session length), not from the category.

## 3. Generic-AI tells to rule out

Unless the brief deliberately asks for one, tell the receiving model to avoid these defaults and to replace them with a choice that fits the product:

**Page structure**
- Pages built from rows of same-size cards, each with an icon, a heading and a line of text. Cards inside cards are always wrong.
- The "hero metric" block: huge number, tiny label, a few supporting stats, an accent colour.
- A small uppercase label (eyebrow or kicker) above every heading. Delete it.
- Section numbers like 01 / 02 / 03 when the order carries no meaning.
- A modal for a task that needs neither interruption nor protected focus.

**Surface habits**
- Gradient-filled text (use weight or size for emphasis).
- Glass and blur used as decoration rather than for a specific effect.
- A coloured bar down one side of a rounded box. Use a full border, a tint, or a leading icon or label.
- Hard offset shadows (`4px 4px 0`) outside a deliberately neo-brutalist style; glowing zero-offset halos.
- Sparklines, progress rings and soft rounded panels standing in for real content.
- Monospace type as a "technical" costume rather than for code, data or measurements.
- System fonts (Arial Black, Impact, the platform sans) as the display voice. Choose and self-host a real typeface.
- Emoji or Unicode symbols used as icons. Use one icon set with consistent stroke and weight.
- Gray secondary text on a coloured background (tint it from the background hue instead).
- Purple-to-blue gradients and one sans-serif font for everything, picked by habit.

## 4. The craft floor (checks before calling it done)

These are mechanics, not style. Ask the receiving model to verify each on the rendered page at real sizes:

- **Contrast:** body and placeholder text at least 4.5:1, large text at least 3:1 (WCAG 2.2 AA).
- **Spacing:** tight inside a group, generous between groups, more space above a heading than below it.
- **Type:** body line length about 65 to 75 characters; a clear type scale with visible steps in size and weight; letter-spacing no tighter than -0.04em on display text; balanced headings; no overflow at any breakpoint with real copy.
- **Depth:** shadows have an offset and a soft blur. Each surface uses a border or a shadow for elevation, not both.
- **Motion:** one authored moment rather than the same fade on every section; ease-out curves; respect `prefers-reduced-motion`.
- **States:** hover, focus-visible, active, disabled, loading, error and empty all designed; controls actually work; keyboard focus visible.
- **Browser surfaces:** themed text selection, caret, scrollbars, focus rings, link underline offset; tabular numerals for figures that line up.
- **Copy:** the product's own words; buttons name their action ("Save changes", not "Submit"); errors say what went wrong and how to recover. Never invent claims or replace factual copy without asking.
- **Coverage:** every requirement in the brief is present and findable within a few seconds.

## 5. How to review a design

When the deliverable is a critique or audit, ask for this method so results are comparable between runs:

1. **Heuristic scores.** Score each of Nielsen's ten usability heuristics from 0 (absent) to 4 (excellent): visibility of system status; match with the real world; user control and freedom; consistency and standards; error prevention; recognition rather than recall; flexibility and efficiency; aesthetic and minimalist design; helping users recognise, diagnose and recover from errors; help and documentation. Mark any that do not apply.
2. **Cognitive load.** Check single focus, chunking (four or fewer items per group), grouping, visual hierarchy, one decision at a time, four or fewer visible options at a decision point, no need to remember information from a previous screen, progressive disclosure. Two or three failures is moderate load; four or more is critical.
3. **Findings with severity.** Each defect is its own numbered finding with location, the heuristic it breaks, what is wrong and the fix, rated:
   - **P0 Blocking:** prevents task completion; fix now.
   - **P1 Major:** significant difficulty or confusion; fix before release. (If a user would contact support about it, it is at least P1.)
   - **P2 Minor:** annoying but has a workaround; fix next pass.
   - **P3 Polish:** no real user impact; fix if time permits.
4. **Evidence first.** Inspect the rendered page (phone around 390×844 and desktop) before reading code; run automated checks (axe, Lighthouse, `npx impeccable detect`) separately from the visual judgment so the tool output does not anchor it.
5. **Next steps.** For each heuristic below 4, name which findings would raise it.

## 6. Lines to paste into prompts

- "Before building, restate the brief in five bullets: audience, primary action, surface mode, what must not change, anti-goals. Then build."
- "Treat the brand fonts, colours and copy I give you as fixed, even if you would choose differently."
- "This is a refinement: keep the existing identity, copy and behaviour, and change only <SCOPE>." / "This is a redesign: keep all content and functionality, and replace the visual design."
- "Avoid these defaults unless I ask for them: <paste section 3 items relevant to the task>."
- "Before finishing, check the rendered page at 390×844 and 1440×900 against: <paste section 4 items>. Report anything you could not satisfy."
- "Use real content and realistic data ranges; never lorem ipsum."

## Sources

- Impeccable design skill, `skill/SKILL.src.md`, `reference/craft-floor.md`, `reference/critique.md`, `reference/critique-rubric.md`, `reference/shape.md` (Paul Bakaus, Apache-2.0): https://github.com/pbakaus/impeccable (checked December 2026).
- Jakob Nielsen, "10 Usability Heuristics for User Interface Design", Nielsen Norman Group: https://www.nngroup.com/articles/ten-usability-heuristics/
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2, success criteria 1.4.3 and 1.4.11: https://www.w3.org/TR/WCAG22/
- Nelson Cowan, "The magical number 4 in short-term memory", Behavioral and Brain Sciences 24(1), 2001.

# Integration: Impeccable (frontend design skill)

**Use this file whenever a request asks an AI to design, build, redesign, review or improve a user interface**: a website, landing page, web app, dashboard, component, form, onboarding flow, empty state, design system, or a native iOS or Android screen. Prompts for that kind of work are written so the receiving AI uses Impeccable when it has it, and falls back to the same standards (in [`guides/design-quality.md`](../guides/design-quality.md)) when it does not.

Impeccable, by Paul Bakaus, is an open-source (Apache-2.0) skill for coding agents that raises the design quality of frontend work. It gives the agent a vocabulary of named design moves, review procedures, and a deterministic detector for the visual habits that make AI-built interfaces look generic. Official repository: https://github.com/pbakaus/impeccable. Docs: https://impeccable.style/docs. Details below were checked against the repository (version 4.13) in December 2026; commands change between releases, so re-check the README if something does not match.

It is not backend tooling. Do not route API, database or infrastructure prompts here unless they also change what a user sees.

## 1. Why the machine uses it

Ask an agent for "a nice landing page" with no other guidance and you get the same defaults every time: one sans-serif font for everything, purple-to-blue gradients, grids of identical icon cards, a small label above every heading, gray text on coloured backgrounds. Impeccable fixes this in three ways that matter to a prompt writer:

1. **Named moves instead of vague adjectives.** "Make it pop" becomes `bolder`; "it's too busy" becomes `quieter` or `distill`. Each command loads a playbook for that one move, so a prompt that names the command gets expert behaviour without spelling it out.
2. **A reviewer.** `critique` scores a design against Nielsen's ten usability heuristics and ranks findings P0 to P3. `audit` checks accessibility, performance, theming and responsive behaviour.
3. **A detector.** `npx impeccable detect` runs deterministic rules (63 at the time of writing) that flag generic-AI tells and quality problems such as cramped padding and skipped heading levels. No AI model or API key is needed, so it also works in CI.

## 2. Installing it (where the receiving agent runs)

It installs into a project, for the coding tool that will do the work. Node.js is required for `npx`.

| Tool | Install |
|---|---|
| Any supported agent (Claude Code, Codex CLI, GitHub Copilot, Gemini CLI, Cursor, OpenCode, Kiro and others) | From the project root: `npx impeccable install`, then reload the tool. |
| Claude Code (plugin route) | `/plugin marketplace add pbakaus/impeccable`, then open `/plugin` and install Impeccable. |
| No agent (terminal or CI) | `npx impeccable detect <path or URL>`; nothing to install first. |

Then, once per project, run `/impeccable init` (on Codex: `$impeccable init`). It reads the code, asks only what it cannot infer, and writes `PRODUCT.md` (who the product is for, what it must do, constraints). `/impeccable document` captures an existing visual system in `DESIGN.md`. Every later command reads both files, so a prompt should tell the agent to run `init` first if `PRODUCT.md` is missing.

Chat-only models (claude.ai without Claude Code, ChatGPT, Gemini in the browser) cannot run Impeccable. For them, write the standards into the prompt itself using [`guides/design-quality.md`](../guides/design-quality.md).

## 3. The command vocabulary

Invoke as `/impeccable <command> <target>`, for example `/impeccable critique the pricing cards`. Narrow targets work best: one section reviewed closely beats a whole page at a glance. A plain description (`/impeccable redo this hero section`) also works.

| Group | Command | Use when the user says something like… |
|---|---|---|
| Plan and set up | `shape` | "plan the screen before coding", "what should this page contain" (returns a brief, no code) |
| | `init` | first use in a project; writes `PRODUCT.md` |
| | `document` | "write down our design system"; writes `DESIGN.md` from the code |
| | `extract` | "pull these into reusable components or tokens" |
| Review | `critique` | "what's wrong with this design", "review my UI" (scored UX review) |
| | `audit` | "check accessibility", "is it responsive", technical quality report |
| Steer | `bolder` | "it's bland", "make it pop", "more striking" |
| | `quieter` | "too loud", "too busy", "calm it down" |
| | `distill` | "simplify", "too much going on", "strip it back" |
| | `colorize` | "it's all gray", "needs colour" |
| | `typeset` | "fonts look off", "fix the hierarchy", "text sizes are wrong" |
| | `layout` | "spacing is weird", "feels cramped", "alignment" |
| | `animate` | "add transitions", "feels static", "interaction feedback" |
| | `delight` | "give it personality", "memorable touches" |
| | `overdrive` | "go all out": shaders, spring physics, scroll-driven effects |
| Finish | `polish` | "final pass before launch" |
| | `harden` | "make it production ready": errors, long text, translation, edge cases |
| | `clarify` | "labels and error messages are confusing" (UX copy) |
| | `adapt` | "fix it on mobile", "tablet layout" |
| | `optimize` | "UI is slow", "janky scrolling" (rendering and loading performance) |
| | `onboard` | "first-run experience", "empty states" |
| Iterate live | `live` | pick an element in the running site and cycle through variants (local dev server only) |
| | `generate` | "give me versions of this header to choose from" |

`craft` is a deprecated alias for a plain build request. `live`, `generate` and the detector are web-only; they do not apply to native iOS or Android code.

### Surface modes

Impeccable sets ambition by what the visitor is doing on that surface, not by the product. Name the mode in a prompt when it is clear:

| Mode | The visitor… | Examples | What good looks like |
|---|---|---|---|
| **Persuade** | decides and acts | landing, marketing, pricing pages | bold, distinct, a clear point of view, real imagery |
| **Operate** | completes a task | apps, dashboards, admin tools | scanability, consistency, familiar patterns, precision |
| **Read** | understands something | docs, articles, help centres | structure for comprehension first |
| **Experience** | is inside the work | portfolios, galleries, showcases | the work leads, interface chrome recedes |

## 4. How to write a prompt that uses it

For a coding agent that has (or can install) Impeccable, write an **agent prompt** with these parts:

1. **Preflight.** "If Impeccable is not installed, run `npx impeccable install` and reload (ask me first if you cannot). If `PRODUCT.md` is missing, run `/impeccable init`." Add `/impeccable document` when the site already has a look to preserve.
2. **The brief, in Impeccable's terms.** Audience and situation, the primary action or understanding, the surface mode, real content and assets, states and data ranges that matter, what must not change, and binding constraints (stack, accessibility level, browsers, locales). Supply brand facts (fonts, colours, voice) as fixed, because the brief overrides Impeccable's own taste.
3. **Refinement or redesign, said explicitly.** Refinement keeps the existing identity, copy and behaviour and changes only the named scope. Redesign keeps product truth, content and function but replaces the look. Never leave the agent to guess which.
4. **The command sequence**, each with a narrow target. Typical chains:
   - Improve an existing page: `critique <section>` → the steer commands its findings point to → `harden` → `polish`.
   - New page: `init` (if needed) → `shape <page>` → confirm brief → build → `critique` → `polish`.
   - Accessibility or quality pass: `audit <page>` → fix P0 and P1 → `adapt` → re-run `audit`.
5. **Verification.** Look at the rendered page at real sizes (phone 390×844 and desktop at minimum), run `npx impeccable detect --json <files or URL>` and fix or justify every finding, and re-run `critique` or `audit` to show the score moved.
6. **Boundaries.** Ask before replacing factual copy, adding claims, adding dependencies or paid assets; one logical change per commit; never point `live` mode at a deployed site.
7. **Final report.** Before and after heuristic scores, findings fixed by severity, detector results, screenshots or paths to them, and anything left undone with the reason.

For a receiver without Impeccable, keep parts 2, 3, 5 (minus the detector), 6 and 7, and paste the relevant checks from [`guides/design-quality.md`](../guides/design-quality.md) into the prompt's requirements.

In "Tips for running it", tell the user how to install Impeccable (section 2) and that `PRODUCT.md` makes every later run better.

## 5. Using the detector in a prompt or CI

```bash
npx impeccable detect src/                 # scan a folder
npx impeccable detect https://example.com  # scan a rendered page (uses an installed Chrome or Edge)
npx impeccable detect --json .             # machine-readable
npx impeccable detect --sarif src/         # for GitHub code scanning
npx impeccable detect --list-rules         # every rule with its id
```

Exit code 2 means findings, 1 means a target could not be scanned. A prompt for a CI or review agent can require "zero new detector findings in changed files".

## Sources

- Impeccable repository, README, `skill/SKILL.src.md` and `skill/reference/` (Paul Bakaus, Apache-2.0): https://github.com/pbakaus/impeccable (checked December 2026, version 4.13.16).
- Impeccable documentation: https://impeccable.style/docs

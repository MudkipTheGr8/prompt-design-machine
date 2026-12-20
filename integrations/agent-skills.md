# Integration: agent skills, stage by stage

**Use this file whenever a prompt is for a coding agent working on software or a user interface, whenever a user asks to be "grilled" or wants a plan stress-tested, and in Stage 7 of every run.** It says which installed skill belongs to which stage of the machine ([`MACHINE.md`](../MACHINE.md), section 3), what each one does, and how to write it into a prompt.

A skill is a folder with a `SKILL.md` file that an agent loads on demand (Claude Code, Cursor, Codex CLI, OpenCode, Gemini CLI and others support the format). This repository has 49 third-party skills installed at project scope in [`.claude/skills/`](../.claude/skills/), pinned in [`skills-lock.json`](../skills-lock.json). The descriptions below are in our own words; the skill files themselves are the authority. Details were checked against each source repository in December 2026. Skills change often, so re-read a `SKILL.md` when something here does not match.

Skills help the machine in two ways:

- **The machine uses them while it writes a prompt** (section 2). Grilling sharpens Stage 2, vocabulary skills sharpen Stage 4, and the de-slop and code-judo rules sharpen Stage 7.
- **The prompt hands them to the receiving agent** (sections 3 to 5). A prompt for a coding agent names the skill to run at each step, so the agent gets an expert procedure without the prompt spelling it out. A chat model with no skills gets the substance pasted in instead.

## 1. The stage map

| Stage | Skills the machine uses itself | Skills the prompt hands to the receiving agent |
|---|---|---|
| **1. Parse** | `ask-emil` (its flow tells you where a UI request sits: research, build, break, or upkeep) | `improve-codebase-architecture` when the real goal is "this codebase is hard to change" (the deliverable becomes a ranked architecture review, not a rewrite) |
| **2. Clarify** | `grill-me` / `grilling` (grilling mode, section 2.1) | `grill-me` as the first link of a chain when the user's plan is still fuzzy; `domain-modeling` to pin down terms |
| **3. Route** | This file, from the [`INDEX.md`](../INDEX.md) row for coding-agent and UI work | `ui-research` (prior art first), `pick-ui-library` (choose the dependency before building) |
| **4. Elevate** | `animation-vocabulary`, `emil-design-eng`, `apple-design`, the `better-*` skills (exact values), `codebase-design` (architecture vocabulary), `thermo-nuclear-code-quality-review` and `migrate-oxlint-config` (their standards and method) | The same skills, named in the prompt so the agent loads the full rules |
| **5. Architecture** | Pick the workflow skill that matches the job (section 5) | Builders (`animate`, `choreograph`, `gestures`, `animate-expo`, `ask-sonner`, `build-design`, `write-swift`, `mobile-native`), explorers (`prototype`, `variant`, `state-machine`), upkeep audits (`improve-animations`, `find-animation-opportunities`, `remove-animations`), long runs (`afk`), migrations (`migrate-oxlint-config`) |
| **6. Draft** (requirements and self-check) | Write the verification step from these | `create-verification-skill`, `break-ui`, `break`, `interrupt-ui`, `fix-layout-shift`, `animation-performance`, `viewport-audit`, `better-accessibility` |
| **7. Critique** | The prompt-slop and prompt-judo pass (section 2.3), adapted from `deslop` and `thermo-nuclear-code-quality-review` | Final review step: `thermo-nuclear-code-quality-review` then `deslop` for code; `interface-review`, `better-interface`, `review-animations` for UI |
| **After delivery** ("Tips for running it") | Suggest one follow-up | `learn-taste` (turn the session's corrections into rules), `upskill` (tooling from past sessions), `/maintain-verification-skill` (keep a verification skill current; part of the same pstack plugin, not installed here) |

## 2. How the machine uses skills itself

### 2.1 Stage 2: grilling mode

Normal Stage 2 asks at most three questions. Switch to grilling mode instead when the user says "grill me", "stress-test this", "interview me", or asks for a plan, spec or design with many decisions that depend on each other and says they want it thorough. This follows the `grilling` skill (Matt Pocock), which `grill-me` calls.

1. Treat the request as a **design tree**: each decision opens the decisions that depend on it.
2. Each round, ask only the **frontier**: the questions whose prerequisites are already settled. Number them, and give your recommended answer under each, worded so that "yes" accepts it.
3. Find facts yourself (files, repository, glossaries, the web). Only decisions go to the user.
4. Recompute the frontier after every answer. Stop when it is empty and the user agrees you share an understanding. Then continue to Stage 3 with no further questions.

Format each question as:

```
Q1 - <short title>: <the question, with options if there are any>
Recommended: <your answer>
```

In Claude Code, `/grill-me` runs the same procedure. If the user wants the receiving agent to do the grilling (for example, before it implements a feature), put `/grill-me` as the first step of the prompt instead.

### 2.2 Stage 4: borrowing vocabulary

When you run inside this repository with file access, open these skill files for exact words and values, the same way you open a glossary section:

| The request is about… | Read | What you take from it |
|---|---|---|
| A motion effect described loosely ("the bouncy thing", "it slides and fades") | `.claude/skills/animation-vocabulary/SKILL.md` | The exact term for the effect, so the prompt names it |
| Interaction polish, press states, popovers, tooltips | `emil-design-eng`, `apple-design` | Easing direction, duration ranges, origin, interruptibility rules |
| Surfaces, type, colour, layout, copy, accessibility | `better-ui`, `better-typography`, `better-colors`, `better-layout`, `better-writing`, `better-accessibility` | Exact values (radii, shadows, contrast targets, type scale rules) |
| Restructuring code, "it's a mess", testability | `codebase-design` | The deep-module vocabulary: module, interface, depth, seam, adapter, leverage, locality, and the deletion test |
| Code review standards | `thermo-nuclear-code-quality-review` | The 1,000-line file rule, no ad-hoc branching, prefer deleting complexity to moving it |
| Moving a JS/TS project to a new linter preset | `migrate-oxlint-config` | Passing baseline first, then one rule per commit |

Without file access (the single-file bundle in a chat), use the matching glossary instead: [web-design](../glossaries/web-design.md) sections 3 to 7 for UI, [computer-engineering](../glossaries/computer-engineering.md) section 10 for software practice. Do not quote a skill's exact values from memory.

### 2.3 Stage 7: the prompt-slop and prompt-judo pass

`deslop` strips what an AI adds to code that a careful human would not. `thermo-nuclear-code-quality-review` refuses work that is merely correct when a restructure would make it much simpler. Apply both ideas to your own draft prompt, after the rubric:

**Slop to remove**

- Instructions the receiving model follows anyway ("be accurate", "think carefully", "you are a helpful assistant").
- Hedges and filler ("try to", "if possible", "it is important to note").
- The same requirement stated twice in different words.
- Defensive rules for situations the inputs cannot produce.
- Emphasis by capitals or repeated "MUST" where a reason would do.

**Judo moves to look for**

- Can one well-chosen requirement replace three special cases? (Name the standard or the skill instead of listing its rules.)
- Can a whole section go because the output format already forces the behaviour?
- Is a chain doing what one prompt could, or one prompt cramming what should be a chain?

Keep the prompt's behaviour the same while you cut. Only the wording gets shorter.

## 3. The engineering skills

| Skill | Source | What it does | Stage | Invoke |
|---|---|---|---|---|
| `grill-me` | mattpocock/skills | Entry point that runs `grilling` | 2 | User types `/grill-me` |
| `grilling` | mattpocock/skills | Interviews the user in rounds over a design tree until every decision is settled (section 2.1) | 2 | Loads on "grill" phrases |
| `improve-codebase-architecture` | mattpocock/skills | Finds shallow modules in the parts of the code that change most, writes an HTML report of "deepening" candidates with before-and-after diagrams, then grills the user through the chosen one | 1, 5 | User types `/improve-codebase-architecture` |
| `codebase-design` | mattpocock/skills | Shared vocabulary and principles for deep modules; "design it twice" with parallel sub-agents | 4 | Loads when designing a module's interface |
| `domain-modeling` | mattpocock/skills | Keeps `GLOSSARY.md` and ADRs (`docs/adr/`) current as decisions are made | 2, 5 | Loads when domain terms or decisions come up |
| `create-verification-skill` | cursor/plugins (pstack) | Writes a project-local `verify-<app>` skill: launch, health check, drive the real app like a user, capture evidence, clean up, plus a feature map; then proves it by running it once | 6 | User types `/create-verification-skill` |
| `thermo-nuclear-code-quality-review` | cursor/plugins (cursor-team-kit) | A very strict maintainability review of the branch: looks for restructures that delete complexity, blocks files pushed past 1,000 lines, ad-hoc conditionals, thin wrappers, casts and logic in the wrong layer | 7 | User types `/thermo-nuclear-code-quality-review` |
| `deslop` | cursor/plugins (cursor-team-kit) | Removes AI-style noise from the branch diff: needless comments, abnormal try/catch, casts to `any`, deep nesting; keeps behaviour the same | 7 | Loads on "deslop", "remove slop" |
| `migrate-oxlint-config` | cloudflare/oxlint-config | Moves a JS/TS project to `@cloudflare/oxlint-config`: one passing baseline commit with new failures switched off, then one commit per rule, fixed or kept off with a reason | 4, 5 | Loads on Oxlint migration requests |

Notes:

- `improve-codebase-architecture` writes its report to the OS temp folder and opens it in a browser; it needs a machine with one. It reads `GLOSSARY.md` and `docs/adr/` if the project has them.
- `create-verification-skill` installed from the Claude Code build of pstack. It mentions a Claude Code adapter file that is not shipped with the single skill. Its one practical effect: write the generated skill to `.claude/skills/verify-<app>/`, not `.cursor/skills/`. Put that line in any prompt that uses it in Claude Code.
- `thermo-nuclear-code-quality-review` and `deslop` both work on "the current branch's changes against main". A prompt using them must say which branch and which base.

## 4. The UI craft skills

Two collections, installed in full. Emil Kowalski's (`emilkowalski/skills`) goes deep on motion and interaction feel. Jakub Krehel's (`jakubkrehel/skills`) covers the whole interface in domains (accessibility, layout, writing, typography, colour, UI polish, motion), with workbench and review tools around them. They overlap on motion: use `animate` and its companions for a motion build, `better-motion` when motion is one part of a wider polish job. For any UI prompt, [Impeccable](impeccable.md) still sets the overall design direction (the brief, the surface mode, the generic-AI tells to avoid); use these skills for motion, exact values and verification.

"User" in the Invoke column means the skill has model invocation switched off: the user must type the command, or the prompt must tell the agent to read that `SKILL.md` and follow it.

### Emil Kowalski

| Skill | What it does | Stage | Invoke | Trigger words |
|---|---|---|---|---|
| `ask-emil` | Router: recommends one skill or sequence for the situation | 1 | User | "which skill" |
| `ui-research` | Studies how the best products and libraries solve a UI question, measures them, and returns one recommendation with exact values (or a hand-off prompt) | 3 | Auto | "how do the best apps do this", references, prior art |
| `pick-ui-library` | Picks a vetted library for toasts, dialogs, drawers, command menus, charts, drag and drop and so on | 3 | User | "which library" |
| `animation-vocabulary` | Turns a loose description of a motion effect into its proper name | 4 | Auto | "what's it called when…" |
| `emil-design-eng` | Core design-engineering rules for polish and interaction details | 4 | Auto | polish, feel, hover and press states |
| `apple-design` | Apple-style fluid, physical, interruptible motion and materials for the web | 4 | Auto | springs, sheets, momentum, "feel like iOS" |
| `animate` | Builds one web animation, deciding in order: whether to animate, purpose, tool, properties, curve, duration, interruption, exit | 5 | Auto | "animate this" |
| `choreograph` | Coordinates several elements moving together: order, overlap, staggers, hero entrances | 5 | Auto | "one after another", stagger |
| `gestures` | Drag, swipe and sheet interactions that track the finger and stay interruptible | 5 | Auto | drag, swipe, drawer, snap points |
| `animate-expo` | The same decisions for React Native and Expo, with haptics and off-JS-thread motion | 5 | Auto | React Native, Expo |
| `ask-sonner` | Using the Sonner toast library correctly | 5 | Auto | toasts, Sonner |
| `mobile-native` | Small CSS and meta fixes that make a web app feel native on phones (100vh bug, tap highlight, zooming inputs, safe areas) | 5, 6 | Auto | "feels wrong on my phone" |
| `write-swift` | Modern Swift and Swift 6 concurrency for native iOS | 5 | Auto | Swift, SwiftUI, iOS native |
| `prototype` | Builds several genuinely different versions behind a live picker, then promotes the chosen one | 5 | User | "give me a few options" |
| `improve-animations` | Read-only audit of all motion in a codebase, with prioritised plans another agent can execute | 5 | Auto | "make the app feel better" |
| `find-animation-opportunities` | Read-only: proposes motion where it would help, with values, and rejects the rest | 5 | Auto | "feels static" |
| `remove-animations` | Removes motion the interface does not need, and only subtracts | 5 | Auto | "too much is moving", "feels slow" |
| `break-ui` | Renders the UI with worst-case data behind a toggle and reports what breaks | 6 | Auto | "try the worst case" |
| `interrupt-ui` | Interrupts every animation halfway and fixes the ones that jump or ignore input | 6 | Auto | "jumps when I click quickly" |
| `fix-layout-shift` | Finds and fixes content that jumps on load or after interaction, with before-and-after video | 6 | Auto | CLS, "the button moved" |
| `animation-performance` | Keeps animation inside the frame budget and finds the cause of dropped frames | 6 | Auto | janky, stutters |
| `review-animations` | Strict review of motion code; approval has to be earned | 7 | User | "does this animation feel right" |
| `learn-taste` | Turns the session's design corrections into rules in `DESIGN.md`, a project skill or a lint check | After | User | "stop making that mistake" |

### Jakub Krehel

| Skill | What it does | Stage | Invoke | Trigger words |
|---|---|---|---|---|
| `better-accessibility` | Keyboard and focus, ARIA, names, forms, announcements, motion and zoom against WCAG 2.2 | 4, 6 | Auto | accessibility, screen reader |
| `better-colors` | Palettes, semantic tokens, format conversion, contrast measurement | 4 | Auto | colour, palette, contrast |
| `better-layout` | Grouping, alignment, reading order, responsive structure, room for translation and RTL | 4 | Auto | spacing, alignment, responsive |
| `better-typography` | Type scale, spacing, font features, wrapping, truncation, punctuation | 4 | Auto | fonts, hierarchy |
| `better-ui` | Exact values for radii, optical alignment, shadows and icon states | 4 | Auto | polish, shadows, icons |
| `better-writing` | Interface copy: labels, errors, empty states, confirmations | 4 | Auto | copy, error messages |
| `better-motion` | Whether to animate, with exact duration, easing, scale and distance, and recipes for common moves | 4, 5 | Auto | transitions, enter and exit |
| `build-design` | Builds UI from a Figma file or image using the project's own tokens and components, then compares against the design | 5 | Auto | Figma, "match this design" |
| `variant` | Three deliberately different versions of one component behind a picker | 5 | User | "show me versions" |
| `state-machine` | Throwaway page showing every state of one component with mock data and a switcher | 5 | User | states, empty and error states |
| `afk` | Works for hours while the user is away: finds improvements, builds the best on a local branch, leaves a report | 5 | User | "while I'm away" |
| `break` | Renders one component under every reachable scenario on one page and marks what broke | 6 | User | stress test |
| `viewport-audit` | Sweeps every route from 320 px to wide desktop, fixes breaks, saves annotated before-and-after screenshots (ships a Playwright script) | 6 | User | "fix it on mobile", every width |
| `better-interface` | Reviews a screen or flow across all seven domains and returns one ranked report | 7 | Auto | "review my UI" |
| `interface-review` | Reviews a branch, PR or uncommitted change for interface problems it introduced | 7 | User | review this PR's UI |
| `explain-interface` | Explains how a live site or screenshot effect was built | 3 | User | "how did they build this" |
| `upskill` | Reads past agent sessions on a project and proposes the skills, hooks and automations that would save the most time | After | User | workflow, automation |

## 5. Writing a prompt that uses skills

1. **Choose by stage, not by count.** Name the one or two skills that fit each step of the job. A prompt that lists ten skills gets none of them applied well.
2. **Use the exact command and say who runs it.** For an auto skill: "Use the `fix-layout-shift` skill." For a user-invoked skill: "Read `.claude/skills/review-animations/SKILL.md` and follow it" (or tell the user to type `/review-animations` in "Tips for running it").
3. **Order the steps as the stage map does:** clarify, research, build, verify, review.
4. **Give the scope each skill needs:** the branch and base for `thermo-nuclear-code-quality-review` and `deslop`; one component for `break`, `variant` and `state-machine`; the dev-server URL and routes for `viewport-audit`.
5. **Add a fallback line** so the prompt still works where the skill is missing: "If the skill is not installed, apply these checks instead:" followed by three to six checks from section 2.2 or the glossary.
6. **For a chat model with no skills**, leave the skill names out and write the substance in as requirements.

Lines to adapt:

```
Before writing code, run /grill-me with me until we agree on the plan.
Build the change. Then prove it works with the project's verify skill; if there is none, run /create-verification-skill first (write it to .claude/skills/verify-<app>/).
When it works, run /thermo-nuclear-code-quality-review on <BRANCH> against <BASE>, apply the structural fixes that keep behaviour the same, then run the deslop skill and re-run the verification.
For every animation you add, use the animate skill, then the interrupt-ui skill; finish with /review-animations.
Run the viewport-audit at every width for <ROUTES> on <DEV_SERVER_URL> before you report.
```

Common chains:

| Job | Chain |
|---|---|
| New feature in an existing app | `grill-me` → build → `create-verification-skill` (once per project) → verify → `thermo-nuclear-code-quality-review` → `deslop` |
| "The codebase is a mess" | `improve-codebase-architecture` (report and pick) → `grilling` + `domain-modeling` → implement one candidate → verify → `thermo-nuclear-code-quality-review` |
| New UI component | `ui-research` or `prototype` → `pick-ui-library` → build (`animate`, `better-*`) → `break-ui` / `state-machine` → `interface-review` → `learn-taste` |
| Motion clean-up of an existing app | `improve-animations` (or `remove-animations` / `find-animation-opportunities`) → `animate` per plan → `interrupt-ui` → `animation-performance` → `review-animations` |
| Linter migration | `migrate-oxlint-config` (baseline, then one rule per commit) → `deslop` on the fix commits |

## 6. Installing

**In this repository:** already installed for Claude Code in `.claude/skills/`. Restore them after a clean checkout with `npx skills install` (reads `skills-lock.json`), and refresh with `npx skills update`. Other agents: re-run with `-a <agent>` (for example `-a cursor`, `-a codex`); `-a '*'` installs for all.

**In the user's own project** (put the lines the prompt needs in "Tips for running it"):

```
npx skills add https://github.com/emilkowalski/skills
npx skills add https://github.com/jakubkrehel/skills
npx skills add https://github.com/cursor/plugins --skill create-verification-skill
npx skills add https://github.com/mattpocock/skills --skill grill-me --skill grilling
npx skills add https://github.com/mattpocock/skills --skill improve-codebase-architecture --skill codebase-design --skill domain-modeling
npx skills add https://github.com/cloudflare/oxlint-config --skill migrate-oxlint-config
npx skills add https://github.com/cursor/plugins --skill thermo-nuclear-code-quality-review
npx skills add https://github.com/cursor/plugins --skill deslop
```

`grill-me` only calls `grilling`, and `improve-codebase-architecture` calls `grilling`, `codebase-design` and `domain-modeling`, so install those with them. Add `-g` to install for every project on the machine. The Emil Kowalski skills are also available as a Claude Code plugin (`/plugin marketplace add emilkowalski/skills`), where they are called as `/emil:<skill>`.

Skills run with the agent's full permissions. Read a new skill before trusting it; `viewport-audit` ships Node scripts that need Playwright.

## Sources and licences

- Emil Kowalski, *Skills For Designers and Engineers*, https://github.com/emilkowalski/skills (MIT).
- Jakub Krehel, *skills*, https://github.com/jakubkrehel/skills (MIT).
- Matt Pocock, *skills*, https://github.com/mattpocock/skills (MIT): `grill-me`, `grilling`, `improve-codebase-architecture`, `codebase-design`, `domain-modeling`.
- Cursor, *plugins*, https://github.com/cursor/plugins (MIT): `create-verification-skill` (pstack, Lauren Tan), `thermo-nuclear-code-quality-review` and `deslop` (cursor-team-kit).
- Cloudflare, *oxlint-config*, https://github.com/cloudflare/oxlint-config (Apache-2.0): `migrate-oxlint-config`.
- The `skills` CLI: https://github.com/vercel-labs/skills.

Licence texts for the installed copies are in [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).

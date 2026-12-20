# Example: "make my site look less generic" (web design with Impeccable)

- **Discipline:** web design (visual and UX design)
- **Target model:** a coding agent (Claude Code, Codex or similar) with access to the site's repository
- **Sources used:** [integrations/impeccable.md](../integrations/impeccable.md) §3 to §5; [guides/design-quality.md](../guides/design-quality.md) §1 to §4; web-design §4 Visual design, §6 Typography, §7 Accessibility; prompt-best-practices §5 Agent and system prompts

## Rough request

> My bakery's website looks like every other AI-made site. Can you write a prompt so Claude Code makes it look professional?

## Machine reasoning (not shown to the user)

- **Goal:** a home page that feels like this bakery and gets more pre-orders. **Deliverable:** an agent prompt that critiques, redesigns and verifies. **Risk:** low to medium (could break ordering or change facts).
- **Clarify or assume:** no questions; stack, pages and brand facts become variables. Assume a redesign of the look that keeps all content and the ordering flow.
- **Routing:** UI design request, so [integrations/impeccable.md](../integrations/impeccable.md) applies. Surface mode is **Persuade**.
- **Elevation:** "looks like every other AI site" becomes the named generic tells (identical icon-card grids, eyebrow labels, gradient text, one default sans). "Professional" becomes a design brief, a scored `critique` against Nielsen's heuristics with P0 to P3 findings, the craft floor (WCAG 2.2 AA contrast, type measure, states), the detector, and before-and-after evidence at phone and desktop sizes.

## Machine output

### How I read your request

You want a coding agent to redesign your bakery's home page so it has its own character instead of the stock AI look, without breaking ordering or changing your facts, and to prove the result is better.

### The prompt

```
You are a senior product designer and front-end engineer working in this repository, the website for <BAKERY_NAME>, an independent bakery in <CITY>. The site is built with <STACK>. Use the Impeccable design skill for this work.

Preflight:
1. If Impeccable is not available, run `npx impeccable install` from the repository root and tell me to reload. If you cannot install it, say so and continue using the same standards by hand.
2. If PRODUCT.md is missing, run `/impeccable init` and use these facts instead of asking me: <PRODUCT_FACTS>.
3. Run `/impeccable critique` on the home page (<HOME_PAGE_PATH>) and save the scores as the baseline.

Brief:
- Audience: local customers on their phones, usually deciding what to pre-order for the weekend.
- Primary action: start a pre-order. Secondary: find opening hours and location.
- Surface mode: Persuade. Build the page around one focal idea that only this bakery can claim: <WHAT_IS_UNIQUE> (for example, the 5 a.m. bake seen through the shop window).
- Fixed points you must keep: logo, these brand colours <BRAND_COLOURS>, all prices, hours, address, menu items and the ordering flow. Use our real photos in <PHOTO_FOLDER>; ask before adding stock imagery.
- Scope: redesign. Keep every piece of content and function; replace the visual design of the home page only.
- Anti-goals: it must not feel like a tech start-up, and it must not look like a template.
- Constraints: WCAG 2.2 Level AA; current Chrome, Safari and Firefox; no new runtime dependencies without asking.

Work:
1. Run `/impeccable shape` on the home page with the brief above, and show me the resulting brief before building.
2. Build it. Then run, in order: `/impeccable typeset` and `/impeccable layout` on the hero and menu sections, `/impeccable harden` on the pre-order section (long item names, sold-out items, failed submission), and `/impeccable polish` on the page.
3. Remove these generic patterns wherever they appear: rows of identical icon cards, small labels above headings, gradient text, emoji used as icons, gray text on coloured backgrounds.

Verify before you finish:
- Look at the rendered page at 390×844 and 1440×900.
- Run `npx impeccable detect --json <HOME_PAGE_PATH>` and fix or justify every finding.
- Confirm body text contrast is at least 4.5:1, focus is visible on every control, and the pre-order flow still works end to end.
- Re-run `/impeccable critique` on the home page.

Boundaries: one logical change per commit. Ask before changing any copy, price or claim. Never touch payment code.

Final report: baseline and final heuristic scores side by side; findings fixed, grouped P0 to P3; detector results before and after; paths to screenshots at both sizes; anything you did not do and why.
```

### Fill these in

- `<BAKERY_NAME>`, `<CITY>`: e.g. Crust & Crumb, Hamilton
- `<STACK>`: e.g. Astro 5 with plain CSS, WordPress theme, Next.js
- `<PRODUCT_FACTS>`: two or three lines on who you serve and what you sell
- `<HOME_PAGE_PATH>`: e.g. `src/pages/index.astro`
- `<WHAT_IS_UNIQUE>`: the one thing that makes your bakery yours
- `<BRAND_COLOURS>`: hex values, or "none fixed"
- `<PHOTO_FOLDER>`: where your own photos live

### Assumptions I made

- You want the agent to change the code, not only report.
- Only the home page changes this round.
- The agent can run the site locally and has Node.js for `npx`.

### Why it is built this way

- Names **Impeccable commands** (`critique`, `shape`, `typeset`, `layout`, `harden`, `polish`) so each step loads an expert playbook instead of relying on "make it nicer".
- Replaces "generic" with the **specific tells** to remove, which is what actually makes AI-built sites look alike.
- Sets the **surface mode** (Persuade) and one **focal idea**, so the agent commits to a direction rather than averaging.
- Separates **redesign from refinement** and lists **fixed points**, so facts, prices and ordering survive.
- Requires **evidence**: baseline and final heuristic scores, detector output and screenshots.

### Tips for running it

Install Impeccable first in Claude Code with `/plugin marketplace add pbakaus/impeccable`, or `npx impeccable install` in the project. Run on a branch. Follow-up prompt idea: `/impeccable document` to save the new look as DESIGN.md, then `/impeccable audit` on the other pages.

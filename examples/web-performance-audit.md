# Example: slow online shop (web design)

- **Discipline:** web design and development
- **Target model:** a coding agent (Claude Code, Codex or similar) with access to the site's repository
- **Glossary sections used:** web-design §13 Performance, §11 Frameworks, rendering, and architecture, §12 Tooling, build, and testing, §18 Using these terms in prompts; prompt-best-practices §5 Agent and system prompts

## Rough request

> My shop website is slow. Can you make a prompt for Claude Code to fix it?

## Machine reasoning (not shown to the user)

- **Goal:** a faster site that keeps working and selling. **Deliverable:** an agent prompt that measures, fixes and reports. **Risk:** medium (it can break checkout).
- **Clarify or assume:** no questions; stack and URLs become variables.
- **Elevation:** "slow" becomes the three *Core Web Vitals* (LCP, INP, CLS) with the published "good" thresholds at the 75th percentile, *field data* versus *lab data*, and the usual causes: LCP image not prioritised, render-blocking CSS and JavaScript, unoptimised images, web fonts, third-party scripts, long tasks, missing caching. Agent rules: measure before and after, one change per commit, protect checkout and payments, ask before removing third-party tags.

## Machine output

### How I read your request

You want a coding agent to find out why your online shop is slow, fix the biggest causes safely in your codebase, and prove the improvement with before-and-after measurements.

### The prompt

```
You are a senior web performance engineer working in this repository. The site is an online shop built with <STACK> and hosted on <HOSTING>. Users report it is slow, especially on mobile.

Goal: bring the key pages to "good" Core Web Vitals at the 75th percentile on mobile: LCP at or under 2.5 s, INP at or under 200 ms, CLS at or under 0.1, without changing how the site looks or behaves.

Key pages: <KEY_PAGE_URLS> (home, a category page, a product page, cart).

How to work:
1. Measure first. Run Lighthouse (mobile) on each key page and record LCP, CLS, Total Blocking Time and the LCP element. If field data (CrUX or the site's own RUM) is available at <FIELD_DATA_SOURCE>, record it too, and treat field data as the target and lab data as the diagnostic.
2. Diagnose. For each page, identify the LCP element and its load delay, render-blocking resources, oversized or wrongly formatted images, web font loading, third-party scripts, long tasks on the main thread, layout shifts and their sources, and caching and compression headers.
3. Fix in order of expected impact. Typical fixes include: prioritising the LCP image (fetchpriority, preload, not lazy-loading it), responsive images with srcset and sizes in AVIF or WebP, explicit width and height or aspect-ratio to stop layout shift, font-display and font subsetting, deferring or splitting non-critical JavaScript, breaking up long tasks, and cache-control headers for static assets. Use only fixes that fit this stack.
4. Make one logical change per commit with a message that states the metric it targets. Re-measure after each significant change and keep a running table in PERF_NOTES.md.
5. Run the existing tests and build after each change. Do not ship a change that fails them.

Boundaries:
- Act without asking on changes inside this repository that are easy to revert.
- Ask before removing or delaying any third-party script (analytics, ads, chat, payment), and never change checkout or payment code paths without asking.
- Do not alter visual design or copy. If a fix would change appearance, propose it instead of applying it.
- If a target cannot be reached within the codebase (for example slow server response from the host), report it with evidence and a recommendation.

Final report: a table of each key page with before and after values for LCP, INP or TBT, and CLS; a list of changes with the commit for each; items you chose not to do and why; and recommended next steps.
```

### Fill these in

- `<STACK>`: e.g. Shopify theme, Next.js 15 with App Router, WordPress with WooCommerce
- `<HOSTING>`: e.g. Vercel, Shopify, shared hosting
- `<KEY_PAGE_URLS>`: three or four real URLs
- `<FIELD_DATA_SOURCE>`: PageSpeed Insights, Search Console, or "none"

### Assumptions I made

- The agent can run Lighthouse and your build locally.
- You want fixes applied, not only a report.

### Why it is built this way

- Replaces "slow" with **measurable targets** (the published Core Web Vitals thresholds) so success is unambiguous.
- Separates **field data and lab data**, a distinction performance engineers rely on.
- Lists the **common root causes** by name so the agent checks them systematically.
- Sets **agent boundaries**: what to do freely, what to ask about, and a hands-off rule for checkout.
- Requires **before-and-after evidence** and a running notes file, so the result is verifiable.

### Tips for running it

Run it in a branch. If your shop is on a hosted platform with limited code access, tell the agent which files it can edit. Follow-up prompt idea: ask the agent to add a performance budget check to CI so the gains stick.

# Example: AI-written feature that needs cleaning up (coding agent with skills)

- **Discipline:** computer engineering and software, with web front end
- **Target model:** Claude Code (or another coding agent that loads skills) with access to the repository
- **Sources used:** [integrations/agent-skills.md](../integrations/agent-skills.md) §1 stage map, §3 engineering skills, §4 UI craft skills, §5 writing a prompt that uses skills; computer-engineering §10 Software engineering; prompt-best-practices §5 Agent and system prompts

## Rough request

> An AI built a "saved searches" feature on my branch and it works, but the code is a mess and the dropdown animation feels janky. Write me a prompt to fix it properly.

## Machine reasoning (not shown to the user)

- **Goal:** keep the feature, make the code maintainable and the motion feel right. **Deliverable:** an agent prompt that verifies, restructures, de-slops and polishes, with evidence. **Risk:** medium (a refactor can break working behaviour).
- **Clarify or assume:** no questions; branch, base and dev-server URL become variables. The user did not ask to be grilled, so no grilling step.
- **Stage map ([agent-skills §1](../integrations/agent-skills.md#1-the-stage-map)):** Stage 6 needs proof that behaviour survives, so `create-verification-skill` comes first. Stage 7 for code is `thermo-nuclear-code-quality-review` then `deslop`. "Janky dropdown" is motion: `animation-vocabulary` gives the term (a popover *scale-in from its trigger origin*), `interrupt-ui` and `animation-performance` diagnose, `review-animations` closes.
- **Elevation:** "a mess" becomes the thermo-nuclear standards (no file pushed past 1,000 lines, no ad-hoc branching, delete complexity rather than move it). "Janky" becomes dropped frames or non-interruptible animation, checked on composite-only properties (transform, opacity).
- **Prompt-slop pass:** cut "be thorough" and "write clean code"; replaced a list of six code smells with the skill name plus a three-line fallback.

## Machine output

### How I read your request

You want a coding agent to keep your working "saved searches" feature but restructure the code on your branch so it is easy to maintain, fix the janky dropdown animation, and prove nothing broke.

### The prompt

```
You are a senior front-end engineer cleaning up a feature branch in this repository before review. The branch <BRANCH> (base: <BASE>) adds "saved searches". It works, but it was written quickly by an AI: the code is hard to follow and the saved-searches dropdown animation stutters.

Goal: same behaviour for the user, a branch a strict reviewer would approve, and a dropdown that opens and closes smoothly and can be interrupted.

Work in this order:
1. Prove the current behaviour. If .claude/skills/verify-<APP>/ does not exist, run /create-verification-skill (write the generated skill to .claude/skills/verify-<APP>/, not .cursor/). Use it to drive these journeys on <DEV_SERVER_URL> and save the evidence: create a saved search, apply it, rename it, delete it, and the empty state.
2. Restructure. Run /thermo-nuclear-code-quality-review on <BRANCH> against <BASE>. Apply every structural fix that keeps behaviour the same, preferring changes that delete branches, wrappers and casts over ones that move them. List any finding you chose not to apply, with the reason.
3. Remove slop. Use the deslop skill on the same diff.
4. Fix the motion. Use the interrupt-ui skill on the dropdown, then the animation-performance skill if it still drops frames. The dropdown should scale in from its trigger, animate only transform and opacity, and reverse smoothly if closed halfway.
5. Re-run the verification journeys from step 1 and compare against the saved evidence. Run the existing tests, type check and lint.
6. Finish with /review-animations on the dropdown change.

If a skill above is not installed, apply its intent directly: for step 2, keep each file under 1,000 lines, move special-case conditionals behind one clear abstraction, and delete pass-through wrappers; for step 3, remove needless comments, unusual try/catch and casts to any; for step 4, use transform and opacity only, an ease-out curve on enter, and make the animation retargetable mid-flight.

Boundaries: do not change what the feature does or how it looks at rest. Commit each step separately with a message naming the step. If a journey fails before you change anything, stop and report it rather than fixing around it.

Final report: the review findings applied and declined, the files changed with line counts before and after, the evidence location, the test results, and anything you could not verify.
```

### Fill these in

- `<BRANCH>` / `<BASE>`: e.g. `feature/saved-searches` and `main`
- `<APP>`: a short name for the app, e.g. `shop-web`
- `<DEV_SERVER_URL>`: e.g. `http://localhost:3000`

### Assumptions I made

- The receiving agent is Claude Code and can run the app locally.
- You want fixes applied and committed on the branch, not only a review.

### Why it is built this way

- **Verification before refactor** (`create-verification-skill`): a restructure without saved evidence cannot show behaviour was kept.
- **Strict structural review** (`thermo-nuclear-code-quality-review`) names the real standard for "a mess": delete complexity, do not shuffle it.
- **De-slop after restructure**, so the clean-up applies to the final code.
- **Motion named precisely** (scale-in from the trigger, composite-only properties, interruptible) instead of "make it smooth".
- **A fallback paragraph** keeps the prompt usable where the skills are missing.

### Tips for running it

Install the skills in your project first:

```
npx skills add https://github.com/cursor/plugins --skill create-verification-skill
npx skills add https://github.com/cursor/plugins --skill thermo-nuclear-code-quality-review
npx skills add https://github.com/cursor/plugins --skill deslop
npx skills add https://github.com/emilkowalski/skills --skill interrupt-ui --skill animation-performance --skill review-animations
```

The agent runs the slash commands itself by reading each skill; you can also type `/create-verification-skill`, `/thermo-nuclear-code-quality-review` and `/review-animations` yourself at those steps. Use a high reasoning effort. Follow-up idea: run `/learn-taste` at the end so the corrections become rules for next time.

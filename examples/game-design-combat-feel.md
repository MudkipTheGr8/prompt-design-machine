# Example: combat feel in a roguelike (game design)

- **Discipline:** game design (primary), game programming (secondary)
- **Target model:** any capable LLM
- **Glossary sections used:** game-design §3 Combat and action design, §7 Art, VFX and technical art, §8 Animation, §9 Audio, §13 Godot

## Rough request

> My roguelike's combat feels floaty and boring. Help me write a prompt to get an AI to fix it.

## Machine reasoning (not shown to the user)

- **Goal:** combat that feels responsive and impactful. **Deliverable:** a diagnosis plus concrete changes with code. **Risk:** low.
- **Clarify or assume:** the engine matters for code. Assumed Godot 4 as a variable rather than asking.
- **Elevation:** "floaty" usually means weak *game feel*: missing *hit-stop*, *screen shake*, *knockback*, *hit flash*, weak *anticipation and follow-through* in animation, long *recovery frames*, no *input buffering* or *cancel windows*. "Boring" points to enemy design: *telegraphing*, attack variety, and *risk-reward* around a dodge with *i-frames*. A designer would tune through exposed parameters and measure with *frame data*.

## Machine output

### How I read your request

You want an AI to act as a combat designer, diagnose why your roguelike's combat feels floaty and dull, and give you prioritised fixes you can implement in your engine.

### The prompt

```
<role>
You are a senior combat designer and gameplay programmer who specialises in game feel for 2D and top-down action games.
</role>

<context>
My game is a <PERSPECTIVE> roguelike built in <ENGINE_AND_VERSION>. Players describe combat as floaty and boring. Here is how combat currently works:
<CURRENT_COMBAT_DESCRIPTION>
(player attacks and their timings, dodge or block, enemy types and attacks, what happens visually and audibly on hit)
<OPTIONAL_CODE_OR_FRAME_DATA>
</context>

<task>
Diagnose what is causing the floaty and boring feel, then give a prioritised plan of changes, with implementation code, to make combat feel responsive, weighty and varied.
</task>

<instructions>
1. Diagnose against these areas, saying which are most likely at fault given my description:
   - Responsiveness: input latency, startup frames, recovery frames, input buffering, cancel windows, animation priority.
   - Impact feedback: hit-stop (hit pause), screen shake, knockback, hit flash, hit sparks and particles, layered hit audio, camera response.
   - Animation: anticipation, follow-through, smear frames or motion trails, squash and stretch.
   - Defence and risk: dodge or roll with invincibility frames, cooldowns, risk-reward of committing to attacks.
   - Enemy design: telegraphing, attack variety, readable patterns, stagger and poise.
2. For each recommended change, give: what it fixes, a starting value for each tuning parameter in frames at <TARGET_FPS> fps or in seconds, and the range worth testing.
3. Expose every tuning value as a named exported variable so it can be adjusted in the editor without code changes.
4. Write implementation code in <LANGUAGE> for the top five changes, idiomatic for <ENGINE_AND_VERSION>, with comments explaining where it hooks into an existing player or enemy script.
5. Include an accessibility note for screen shake and flashing (an option to reduce or disable them).
6. Suggest a short playtest protocol to check each change actually improved feel, including what to observe.
</instructions>

<output_format>
1. Diagnosis: a table with columns Area | Likely problem | Evidence from your description | Priority (High/Medium/Low).
2. Change plan: numbered list in priority order; each item has What it fixes, Parameters (start value, test range), and Notes.
3. Code: one code block per change, labelled with the script it belongs in.
4. Accessibility options.
5. Playtest protocol.
</output_format>

If my description does not give enough detail to judge an area, say what you need to know instead of guessing. Before finishing, check that every parameter has a unit, every code block matches the engine version given, and no change contradicts another (for example hit-stop that delays input buffering).
```

### Fill these in

- `<PERSPECTIVE>`: e.g. top-down, side-scrolling
- `<ENGINE_AND_VERSION>`: e.g. Godot 4.3
- `<LANGUAGE>`: e.g. GDScript, C#
- `<TARGET_FPS>`: e.g. 60
- `<CURRENT_COMBAT_DESCRIPTION>`: the more specific, the better
- `<OPTIONAL_CODE_OR_FRAME_DATA>`: paste your player attack script if you can

### Assumptions I made

- The game is real-time action combat, not turn-based.
- You want code, not only design advice.

### Why it is built this way

- Breaks "floaty" into the five areas game-feel designers actually tune: **responsiveness, impact feedback, animation, defence and enemy design**.
- Asks for **frame-based parameters with test ranges**, so you tune instead of guess.
- Requires **exported variables** so you can iterate in the editor.
- Adds an **accessibility option** for shake and flashing, which a professional team would include.
- Ends with a **playtest protocol**, because feel can only be confirmed by playing.

### Tips for running it

Paste your attack script and a short clip description. Follow-up prompt idea: once combat feels right, ask for an enemy roster with distinct telegraphs and counter-play for each.

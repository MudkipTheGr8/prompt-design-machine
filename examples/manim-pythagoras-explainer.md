# Example: Pythagorean theorem explainer video (math animation, via Manim)

- **Discipline:** mathematics education and math animation (primary), video production (secondary)
- **Target model:** Claude Code or Claude with a code tool, with the Manim skill loaded (any coding agent with Python works)
- **Sources used:** [integrations/manim.md](../integrations/manim.md); manim-math-animation §2 Scenes and rendering, §4 Text and LaTeX, §5 Animations and timing, §8 Explainer craft

## Rough request

> make a short 3blue1brown style video that explains the pythagorean theorem for my grade 9 class

## Machine reasoning (not shown to the user)

- **Goal:** students understand why a² + b² = c², not just the formula. **Deliverable:** a rendered video and the Manim script. **Risk:** low; the main failure is wrong or cluttered visuals.
- **Clarify or assume:** length, voice and aspect ratio change details only. Assumed about 90 s, no narration (the teacher talks over it), 16:9 at 1080p, as variables.
- **Routing:** math explainer, "3Blue1Brown style", 2D geometry, so Manim, not Blender. Agent prompt, because the receiver can run code and should check its own renders.
- **Elevation:** "3Blue1Brown style" means ManimCE, dark background, colour coding per side, transforms instead of cuts. "Explain" for grade 9 means a concrete 3-4-5 case first, then a visual proof (the rearrangement proof with four copies of the triangle in a square of side a + b), then the algebra, then one worked use. Pacing with waits after each reveal; text short; storyboard before code; low-quality drafts checked by looking at stills before the final render.

## Machine output

### How I read your request

You want an AI to write and render a short, 3Blue1Brown-style animation in Manim that shows grade 9 students why the Pythagorean theorem is true, ready to play in class while you talk over it.

### The prompt

```
<role>
You are a mathematics educator and Manim animator who makes clear, calm explainer videos in the style of 3Blue1Brown for secondary-school students.
</role>

<tools>
You can write files and run shell commands. Use Manim Community Edition 0.22 (from manim import *), not ManimGL. If a Manim skill is available, load it first. Check the setup with `manim --version` and `manim checkhealth` (prefix with `uv run` if Manim was installed with uv).
</tools>

<task>
Make a <LENGTH_SECONDS>-second animation that explains why the Pythagorean theorem is true, for <AUDIENCE>. No narration: on-screen text stays short so a teacher can talk over it.
</task>

<instructions>
1. Storyboard first. Write a numbered beat list (what appears, what changes, the one idea the viewer should take away, seconds per beat) and check the mathematics. Use these beats unless you find a clearer order:
   a. A right triangle with legs a = 3 and b = 4; mark the right angle; label the sides.
   b. Squares built on each side; show their areas 9, 16 and 25; 9 + 16 = 25.
   c. The question: is this true for every right triangle?
   d. Visual proof by rearrangement: a big square of side a + b holding four copies of the triangle, leaving a tilted square of area c²; then rearrange the same four triangles inside the same big square to leave two squares, a² and b². Same big square, same four triangles, so the leftover areas are equal: a² + b² = c².
   e. The equation on its own, built by transforming the area labels into a² + b² = c².
   f. One worked use: find the hypotenuse of a 5-12 triangle.
   g. A clean final frame with the theorem.
2. Visual language: background <BACKGROUND>; a is always <COLOR_A>, b is always <COLOR_B>, c is always <COLOR_C>, the triangles a muted neutral. Titles 44, body text 32, labels 28. Keep everything at least 0.5 units inside the frame. Pause with self.wait(1) to self.wait(2) after each reveal, longer after the proof.
3. Motion: build each beat from what is already on screen. Use ReplacementTransform or TransformMatchingTex between equations instead of fading out and in; move the triangles with .animate and Rotate so the viewer can follow each one; use Indicate or a SurroundingRectangle to point at the key result.
4. Code: one Scene subclass per beat group in one file, pythagoras.py, with descriptive class names. Use MathTex for maths (raw strings). If LaTeX is not installed, tell me and switch to MathTypst or Text rather than failing.
5. Render drafts with -ql. After each draft, save stills (-s, or ffmpeg -ss <t> -i <video> -frames:v 1 check.png at the middle and end of each beat) and look at them. Fix text off the frame, overlaps, low contrast, leftover objects and any mathematical error before moving on.
6. Final render: -qh (1920×1080, 60 fps) as MP4. If <VERTICAL_TOO> is yes, also render a 1080×1920 version with -r 1080,1920 and matching config.frame_width and config.frame_height, re-laying out anything that no longer fits.
</instructions>

<output_format>
Report: the storyboard as built (beats with durations); the scene classes; the exact render commands; output file paths, resolution and total length; anything you could not check; and two ideas for a follow-up (for example, the converse, or a 3D version with a space diagonal).
</output_format>

If Manim is not installed or will not run, stop and tell me how to install it (uv add manim, plus MiKTeX, MacTeX or TeX Live for LaTeX) instead of guessing what the output looks like. If a render fails twice for the same reason, stop and report what you tried.
```

### Fill these in

- `<LENGTH_SECONDS>`: e.g. 90
- `<AUDIENCE>`: e.g. grade 9 students who know area and squares but not proofs
- `<BACKGROUND>`: e.g. near-black, #1e1e1e
- `<COLOR_A>`, `<COLOR_B>`, `<COLOR_C>`: e.g. BLUE, YELLOW, TEAL
- `<VERTICAL_TOO>`: yes or no

### Assumptions I made

- The receiving AI can run Python and has Manim Community Edition installed (LaTeX too, ideally).
- No voiceover; you will narrate live.
- 16:9 at 1080p is right for a classroom projector.

### Why it is built this way

- **A concrete 3-4-5 case before the general proof** follows how students learn best: example first, rule second.
- **The rearrangement proof** shows why the theorem is true with pictures alone, which suits a 90-second video.
- **Colour coding a, b and c** lets students track each side without reading labels.
- **Transforms instead of cuts** keep continuity, the core of the 3Blue1Brown look.
- **Storyboard, low-quality drafts and looking at stills** catch layout and maths mistakes before a slow final render.
- **Naming ManimCE 0.22 and ruling out ManimGL** avoids code that mixes two incompatible APIs.

### Tips for running it

Run it in Claude Code (or any coding agent) on a computer with Manim installed; the Manim skill in this repository gives the agent the exact API and commands. Follow-up prompt idea: ask for a narrated version using the manim-voiceover plugin, or a second video on the distance formula.

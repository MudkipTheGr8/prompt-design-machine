# Manim and Math Animation Glossary

A working dictionary for writing prompts about math, science and technical explainer animations built with Manim Community Edition (ManimCE). Definitions are in our own words, grounded in the sources at the end. Names in `code` are the real ManimCE 0.22 class, method or flag names, so a prompt can use them directly.

**How to use it in prompts:** swap the user's everyday words for these terms ("show the equation changing" becomes `TransformMatchingTex` between two `MathTex` objects; "a dot that slides along the curve" becomes a `ValueTracker` driving an `always_redraw` `Dot` placed with `axes.c2p`; "zoom in on that part" becomes a `MovingCameraScene` frame animation). When the prompt will render real code, also follow [`integrations/manim.md`](../integrations/manim.md), and the receiving AI can load the [Manim skill](../skills/manim/SKILL.md).

## Contents

1. [Libraries and versions](#1-libraries-and-versions)
2. [Scenes and rendering](#2-scenes-and-rendering)
3. [Mobjects and layout](#3-mobjects-and-layout)
4. [Text, LaTeX and code](#4-text-latex-and-code)
5. [Animations and timing](#5-animations-and-timing)
6. [Graphs, plots and coordinate systems](#6-graphs-plots-and-coordinate-systems)
7. [Camera and 3D](#7-camera-and-3d)
8. [Explainer craft and pedagogy](#8-explainer-craft-and-pedagogy)

---

## 1. Libraries and versions

- **Manim Community Edition (ManimCE)** – The community-maintained library, installed as `manim`, imported with `from manim import *`. The default meaning of "Manim" in prompts.
- **ManimGL** – Grant Sanderson's own fork used for 3Blue1Brown videos, installed as `manimgl`, imported with `from manimlib import *`. Interactive and OpenGL-based, but its API differs; code is not interchangeable with ManimCE.
- **3Blue1Brown style** – The look people usually mean: dark background, blue/yellow/teal palette, smooth transforms between equations, minimal text, one idea at a time.
- **`manim checkhealth`** – Command that tests the install (LaTeX, renderer, dependencies).
- **uv** – The Python package and project manager the Manim docs recommend for installing it (`uv add manim`, `uv run manim ...`).
- **LaTeX distribution** – MiKTeX, MacTeX, TeX Live or TinyTeX. Needed for `Tex` and `MathTex`.
- **Typst** – A newer typesetting language; ManimCE 0.21+ can render it with `Typst` and `MathTypst` when installed with `manim[typst]`. Useful when LaTeX is not available.
- **Plugins** – Add-ons such as `manim-voiceover` (narration synced to animations) and `manim-slides` (presentations from scenes). Third-party; name the plugin explicitly if a prompt depends on it.

## 2. Scenes and rendering

- **Scene** – A Python class whose `construct()` method describes one shot. One file can hold many scenes.
- **`self.play(...)`** – Runs one or more animations together. **`self.add(...)`** shows a mobject at once. **`self.wait(t)`** holds the frame and lets updaters run.
- **Scene types** – `Scene` (2D), `MovingCameraScene` (pan and zoom), `ZoomedScene` (inset magnifier), `ThreeDScene` (3D camera).
- **Quality flags** – `-ql` (480p15, drafts), `-qm` (720p30), `-qh` (1080p60), `-qp` (1440p60), `-qk` (2160p60).
- **`--format`** – Output type: `mp4`, `gif`, `webm`, `mov`, `png` (last frame), `png-sequence` (every frame). Replaced older flags in 0.22.
- **`-s`** – Save only the last frame, as a PNG. Quick for checking layout.
- **`-t`** – Transparent background; use with `mov` or `webm` for compositing over other footage.
- **`-r W,H`** – Custom resolution, for example `-r 1080,1920` for vertical video.
- **`-p`** – Open the result when rendering finishes.
- **Partial movie cache** – Manim caches each `play` call and only re-renders what changed. `manim cache clear` empties it.
- **`manim.cfg`** – Per-folder config file for defaults (background colour, frame rate, quality).
- **Renderer** – Cairo (default, stable) or OpenGL (`--renderer opengl`, faster previews, less complete).

## 3. Mobjects and layout

- **Mobject** – "Mathematical object": anything that can be drawn. **VMobject** is the vector kind (shapes, text, equations); **ImageMobject** is a raster image.
- **`VGroup` / `Group`** – Containers that move and style several mobjects together. `VGroup` for vector mobjects only; `Group` when images are included.
- **Frame units** – The default frame is 8 units high and about 14.2 wide, with `ORIGIN` at the centre. Direction constants: `UP`, `DOWN`, `LEFT`, `RIGHT`, `UL`, `UR`, `DL`, `DR`.
- **Relative placement** – `next_to`, `to_edge`, `to_corner`, `move_to`, `align_to`, `shift`, `arrange`, `arrange_in_grid`; `buff` sets the gap.
- **Safe margin** – Keeping key content about 0.5 units inside the frame edge so it survives cropping and reads on small screens.
- **Stroke and fill** – `stroke_width`, `stroke_color`, `fill_color`, `fill_opacity`.
- **Colour constants** – `BLUE`, `TEAL`, `GREEN`, `YELLOW`, `GOLD`, `RED`, `MAROON`, `PURPLE`, `GREY`, each with shades `_A` (lightest) to `_E` (darkest).
- **`z_index`** – Draw order; higher values are drawn in front.
- **Shapes** – `Dot`, `Line`, `Arrow`, `DashedLine`, `Circle`, `Arc`, `Polygon`, `Rectangle`, `RoundedRectangle`, `Angle`, `RightAngle`.
- **Annotations** – `Brace` and `BraceLabel` (curly bracket with a label), `SurroundingRectangle` (highlight box), `BackgroundRectangle` (darkened panel behind text), `Cross`, `Underline`.

## 4. Text, LaTeX and code

- **`Text` / `MarkupText`** – Text drawn with Pango using installed system fonts; `MarkupText` allows inline bold, italics and colours.
- **`Tex` / `MathTex`** – LaTeX in text mode and maths mode. Always written with raw strings (`r"\frac{a}{b}"`).
- **Substrings** – Splitting an equation into parts (separate arguments, `{{ }}`, or `substrings_to_isolate`) so each part can be coloured or animated alone.
- **`set_color_by_tex`** – Colours every part matching a piece of LaTeX.
- **`Code`** – Syntax-highlighted source code block, coloured by a Pygments style.
- **`DecimalNumber` / `Integer` / `Variable`** – Numbers that update smoothly while something changes.
- **`Paragraph`** – Multi-line text with alignment.

## 5. Animations and timing

- **Creation** – `Create` (traces outlines), `Write` (hand-written look for text), `DrawBorderThenFill`, `FadeIn` (optionally with `shift`), `GrowFromCenter`, `GrowArrow`.
- **Removal** – `FadeOut`, `Uncreate`, `Unwrite`.
- **Transform family** – `Transform` (morph A into B's shape; A stays the object on screen), `ReplacementTransform` (A is replaced by B), `TransformMatchingTex` (matching terms glide to their new places in an equation), `TransformMatchingShapes`, `FadeTransform`.
- **`.animate`** – Turns any method call into an animation (`sq.animate.shift(RIGHT).set_color(RED)`). Interpolates start to end in a straight line, so use `Rotate` for true rotation.
- **Emphasis** – `Indicate`, `Circumscribe`, `Flash`, `Wiggle`, `FocusOn`, `ApplyWave`.
- **Composition** – `AnimationGroup` (together), `Succession` (one after another), `LaggedStart` (staggered by `lag_ratio`).
- **`run_time`** – Length of an animation in seconds (default 1).
- **Rate function (`rate_func`)** – The easing curve: `smooth` (default), `linear`, `there_and_back`, `rush_into`, `rush_from`, and the `rate_functions.ease_*` family.
- **`ValueTracker`** – An invisible number you animate; other objects read it to move or redraw.
- **Updater** – A function attached with `add_updater` that runs every frame; **`always_redraw`** rebuilds a mobject every frame; **`.always`** (0.20+) keeps a method applied, such as staying next to another object.
- **`MoveAlongPath`** – Moves a mobject along a curve.

## 6. Graphs, plots and coordinate systems

- **`Axes`** – A coordinate system with ranges given as `[min, max, step]`; `axis_config={"include_numbers": True}` adds tick labels.
- **`NumberPlane`** – Axes with a background grid, the classic linear-algebra look.
- **`NumberLine`**, **`ComplexPlane`**, **`PolarPlane`**, **`ThreeDAxes`** – Other coordinate systems.
- **`axes.plot(f)`** – Draws a function's graph; **`plot_parametric_curve`**, **`plot_implicit_curve`** for other curve types.
- **`axes.c2p(x, y)`** – "Coordinates to point": converts data values to a screen position. **`p2c`** goes the other way.
- **`get_area`**, **`get_riemann_rectangles`** – Shaded area under a curve and rectangle approximations, for integrals.
- **`get_axis_labels`**, **`get_graph_label`** – Axis and curve labels.
- **`get_secant_slope_group`**, **`get_vertical_line`**, **`get_T_label`** – Calculus helpers for slopes, guides and markers.
- **`BarChart`** – Simple animated bar charts.
- **`Graph` / `DiGraph`** – Graph-theory networks of vertices and edges with automatic layouts (`circular`, `spring`, `tree` and others).
- **`ApplyMatrix`**, **`LinearTransformationScene`** – Show a matrix acting on the plane.

## 7. Camera and 3D

- **Camera frame** – In a `MovingCameraScene`, `self.camera.frame` is a mobject you can animate to pan and zoom; `save_state` and `Restore` return it.
- **`ThreeDScene`** – Scene with a 3D camera set by `set_camera_orientation(phi=..., theta=...)`; `phi` tilts from straight above, `theta` spins around the vertical.
- **Ambient camera rotation** – `begin_ambient_camera_rotation(rate=...)`, a slow continuous orbit.
- **`move_camera`** – Animated change of camera angle.
- **Fixed-in-frame mobjects** – `add_fixed_in_frame_mobjects`, for titles and labels that stay flat while the 3D scene turns.
- **`Surface`** – A parametric surface from a function of (u, v); `resolution` controls how many patches it uses.
- **3D primitives** – `Sphere`, `Cube`, `Prism`, `Cylinder`, `Cone`, `Torus`, `Arrow3D`, `Line3D`.

## 8. Explainer craft and pedagogy

- **Beat** – One step of the explanation, usually one new idea, a few seconds to half a minute.
- **Storyboard** – The ordered list of beats with what appears, changes and is said, written before any code.
- **Visual continuity** – Building each step from what is already on screen (transforming rather than replacing), so the viewer sees how one thing becomes the next.
- **Colour coding** – Keeping one colour per concept throughout (for example, every `a` is blue), so the viewer can track it without labels.
- **Signposting** – Pointing the eye with highlights, arrows, `Indicate` or a camera move before the important change.
- **Pacing** – Pauses (`self.wait`) after reveals so the viewer can read and think; slower around the key result.
- **Cognitive load** – How much the viewer must hold in mind at once; keep on-screen text short and remove what is no longer needed.
- **Worked example before generalisation** – Showing a concrete case (3, 4, 5) before the general rule.
- **Visual proof** – A proof carried by the picture, such as rearranging areas, that needs little or no algebra.

---

## Sources

- Manim Community documentation and reference manual: https://docs.manim.community
- Manim Community changelogs (0.20 to 0.22): https://docs.manim.community/en/stable/changelog.html
- manim on PyPI: https://pypi.org/project/manim
- ManimGL repository: https://github.com/3b1b/manim
- Mayer, R. E. (2009). *Multimedia Learning* (2nd ed.). Cambridge University Press. (Cognitive load and signalling principles.)

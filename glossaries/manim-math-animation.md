# Manim and Math Animation Glossary

A working dictionary for writing prompts about math, science and technical explainer animations built with **ManimGL**, 3Blue1Brown's own Manim (https://github.com/3b1b/manim). Definitions are in our own words, grounded in the sources at the end. Names in `code` are real ManimGL class, method or flag names, so a prompt can use them directly.

**How to use it in prompts:** swap the user's everyday words for these terms ("show the equation changing" becomes `TransformMatchingStrings` between two `Tex` objects; "a dot that slides along the curve" becomes a `ValueTracker` driving a `Dot` placed with `axes.i2gp`; "zoom in on that part" becomes `self.frame.animate.scale(0.5).move_to(...)`). When the prompt will render real code, also follow [`integrations/manim.md`](../integrations/manim.md), and the receiving AI can load the [ManimGL skill](../skills/manimgl/SKILL.md).

## Contents

1. [Libraries and setup](#1-libraries-and-setup)
2. [Scenes, rendering and interactive development](#2-scenes-rendering-and-interactive-development)
3. [Mobjects and layout](#3-mobjects-and-layout)
4. [Tex, text and numbers](#4-tex-text-and-numbers)
5. [Animations and timing](#5-animations-and-timing)
6. [Graphs, plots and coordinate systems](#6-graphs-plots-and-coordinate-systems)
7. [Camera and 3D](#7-camera-and-3d)
8. [Explainer craft and pedagogy](#8-explainer-craft-and-pedagogy)

---

## 1. Libraries and setup

- **ManimGL** – Grant Sanderson's animation engine for 3Blue1Brown videos. Imported with `from manimlib import *`, run with the `manimgl` command, rendered on the GPU. The meaning of "Manim" in this machine.
- **Manim Community Edition (ManimCE)** – A separate fork (`pip install manim`, `from manim import *`) with a different API. Code for one does not run on the other; prompts must not mix them.
- **3Blue1Brown style** – Dark background, blue/yellow/teal palette, smooth transforms between equations, minimal text, one idea at a time, camera moves to direct attention.
- **Editable install** – Installing from a clone of the repository (`pip install -e .`, then `pip install -r requirements.txt`), which the project recommends over the older PyPI package.
- **`custom_config.yml`** – Per-folder settings file: output and asset folders, resolution, frame rate, background colour, TeX template, default font.
- **TeX template** – The LaTeX preamble used for `Tex`. `default` loads many packages (dsfont, tipa, physics…); `basic` loads only the essentials.
- **3b1b/videos** – The public repository of real 3Blue1Brown scene code, the best reference for idiomatic ManimGL.

## 2. Scenes, rendering and interactive development

- **Scene** – A Python class whose `construct()` method describes one shot. `self.play(...)` animates, `self.add(...)` shows at once, `self.wait(t)` holds (1 s by default).
- **`InteractiveScene`** – A `Scene` that adds mouse selection, grabbing and resizing of mobjects in the live window; 3Blue1Brown's default for new work.
- **`ThreeDScene`** – A `Scene` with defaults suited to 3D. Every scene can do 3D through its camera frame.
- **Preview window** – Running `manimgl file.py Scene` without `-w` plays the scene live in a window.
- **`-w` / `-o` / `-s`** – Write a file / write and open it / skip to the last frame (with `-w`, saves a PNG).
- **Quality flags** – `-l` 480p, `-m` 720p, `--hd` 1080p, `--uhd` 4K; `-r WxH` and `--fps` for custom values (default 1920×1080 at 30 fps).
- **`-i` / `-t`** – GIF output / transparent `.mov` output.
- **`-n`** – Start at (or render a range of) animation numbers, to skip ahead while working on a late beat.
- **`-p` presenter mode** – Each `wait` pauses until space or the right arrow is pressed, for live talks.
- **`self.embed()` / `-e LINE`** – Drop into an IPython shell at that point of the scene, with the window still live; `play`, `add`, `wait`, `undo`, `redo` and `reload` work as plain commands there.
- **`checkpoint_paste()`** – In the embedded shell, re-runs the block of code on the clipboard from its last checkpoint, so one section can be tweaked and replayed without restarting the scene.

## 3. Mobjects and layout

- **Mobject** – "Mathematical object": anything drawn. **VMobject** is the vector kind (shapes, text, Tex); **`VGroup`** groups them.
- **Frame units** – The frame is 8 units high (`FRAME_HEIGHT`) and about 14.2 wide (`FRAME_WIDTH`), centred on `ORIGIN`. Directions: `UP`, `DOWN`, `LEFT`, `RIGHT`, `IN`, `OUT`, `UL`, `UR`, `DL`, `DR`.
- **Buffers** – Spacing constants `SMALL_BUFF` (0.1), `MED_SMALL_BUFF` (0.25), `MED_LARGE_BUFF` (0.5), `LARGE_BUFF` (1).
- **Relative placement** – `next_to`, `to_edge`, `to_corner`, `move_to`, `align_to`, `shift`, `arrange`, `arrange_in_grid`, `get_grid`.
- **Stroke and fill** – Set with `set_stroke(color, width, opacity)` and `set_fill(color, opacity)`.
- **Backstroke** – `set_backstroke(width=5)`: a dark outline behind text so it reads over grids and graphs.
- **Colour constants** – `BLUE`, `TEAL`, `GREEN`, `YELLOW`, `GOLD`, `RED`, `MAROON`, `PURPLE`, `PINK`, `GREY`, with shades `_A` (lightest) to `_E` (darkest).
- **Shapes** – `Dot`, `GlowDot`, `Line`, `DashedLine`, `Arrow`, `Vector`, `Circle`, `Arc`, `Polygon`, `Rectangle`, `RoundedRectangle`, `Checkmark`, `Exmark`.
- **Annotations** – `Brace` (curly bracket; `.get_tex()` adds a label), `SurroundingRectangle`, `BackgroundRectangle`.
- **Angles** – `DEG` converts degrees (`90 * DEG`); `PI` and `TAU` for radians.

## 4. Tex, text and numbers

- **`Tex`** – LaTeX in **maths mode** by default. Written with raw strings (`R"\sqrt{2}"`).
- **`TexText`** – LaTeX in text mode, with `$...$` for inline maths.
- **`Text`** – Plain text in system fonts, no LaTeX; styled with `t2c`, `t2f`, `t2s`, `t2w` maps.
- **`t2c` (tex-to-colour)** – A dictionary colouring every occurrence of a substring, the usual way to colour-code variables.
- **Substring indexing** – Selecting part of a Tex by its string, `eq["c^2"]`, or by a regular expression.
- **`isolate`** – A list of substrings to keep as separately addressable pieces when LaTeX draws them out of order.
- **`make_number_changeable`** – Turns a number inside a Tex or TexText into a live `DecimalNumber` that can be updated or animated.
- **`DecimalNumber` / `Integer`** – Number mobjects; **`ChangeDecimalToValue`** and **`CountInFrom`** animate them.
- **`IntegerMatrix` / `DecimalMatrix` / `Matrix`** – Typeset matrices.

## 5. Animations and timing

- **Creation** – `ShowCreation` (draws outlines; ManimCE calls this `Create`), `Write`, `DrawBorderThenFill`, `FadeIn` (with `shift` or `scale`), `GrowFromCenter`, `GrowArrow`.
- **Removal** – `FadeOut`, `Uncreate`.
- **Transform family** – `ReplacementTransform` (A replaced by B), `Transform` (A morphs and stays the object on screen), `TransformFromCopy` (a copy of A becomes B, A stays), `FadeTransform` (cross-fade), `TransformMatchingStrings` (matching substrings of two Tex objects glide into place; `matched_keys`, `key_map`, `path_arc` steer it), `TransformMatchingShapes`.
- **`.animate`** – Turns any method chain into an animation; interpolates straight from start to end, so use `Rotate` for real rotation.
- **`path_arc`** – Makes moving parts swing along an arc instead of a straight line; reads as "rearranging".
- **Emphasis** – `Indicate`, `FlashAround`, `Flash`, `CircleIndicate`, `ShowPassingFlash`, `WiggleOutThenIn`, `FocusOn`.
- **Composition** – `AnimationGroup` (together), `Succession` (in order), `LaggedStart` and `LaggedStartMap` (staggered by `lag_ratio`).
- **`run_time` and `rate_func`** – Duration and easing: `smooth` (default), `linear`, `there_and_back`, `there_and_back_with_pause`, `rush_into`, `rush_from`, `double_smooth`, `overshoot`, `lingering`, `wiggle`.
- **`ValueTracker`** – An invisible number you animate so other objects can follow it.
- **Updaters** – Functions run every frame: `add_updater(lambda m: ...)` or `lambda m, dt: ...` for time-based motion; `always_redraw` rebuilds a mobject each frame; `mob.always.method(args)` re-applies a method; `mob.f_always.method(func)` re-applies it with arguments computed each frame.

## 6. Graphs, plots and coordinate systems

- **`Axes`** – A coordinate system from `(min, max, step)` ranges, sized with `height` and `width`; `add_coordinate_labels()` adds tick numbers.
- **`NumberPlane`** – Axes with a background grid; `apply_matrix` shows a linear transformation of the plane.
- **`ComplexPlane`** – The plane as complex numbers; `apply_complex_function` shows a complex map (after `prepare_for_nonlinear_transform`).
- **`NumberLine`**, **`ThreeDAxes`** – Other coordinate systems.
- **`axes.get_graph(f)`** – A function's graph; `use_smoothing=False` keeps corners, `discontinuities=[...]` leaves gaps.
- **`get_graph_label`** – A label placed near a graph, matching its colour.
- **`c2p` / `p2c`** – Coordinates to screen point and back.
- **`i2gp` (input to graph point)** – The point on a graph above a given x.
- **`get_h_line` / `get_v_line`** – Guide lines from a point to the axes.
- **`get_area_under_graph`**, **`get_riemann_rectangles`** – Shaded area and rectangle approximations for integrals.
- **`ImplicitFunction`** – The curve where f(x, y) = 0.

## 7. Camera and 3D

- **Camera frame (`self.frame`)** – The view as a mobject: shift, scale and animate it to pan and zoom; `to_default_state()` returns.
- **Euler angles** – `theta` spins around the vertical, `phi` tilts down from above, `gamma` rolls. **`reorient(theta, phi)`** sets them in degrees; `increment_theta` and `increment_phi` nudge them.
- **Ambient rotation** – A camera updater such as `self.frame.add_updater(lambda m, dt: m.increment_theta(-0.1 * dt))`.
- **`fix_in_frame()`** – Keeps a title or label flat on screen while the 3D scene turns.
- **Surfaces** – `ParametricSurface` (from a function of u, v), `Sphere`, `Torus`, `Cylinder`, `Cube`, `Prism`; `SurfaceMesh` draws grid lines on them; `TexturedSurface` wraps an image (with an optional night-side image).
- **Light source** – `self.camera.light_source`, a point you can move to change shading.

## 8. Explainer craft and pedagogy

- **Beat** – One step of the explanation, usually one new idea, a few seconds to half a minute.
- **Storyboard** – The ordered list of beats with what appears, changes and is said, written before any code.
- **Visual continuity** – Building each step from what is already on screen (transforming rather than replacing), so the viewer sees how one thing becomes the next.
- **Colour coding** – One colour per concept throughout (for example, every `a` is blue), so the viewer can track it without labels.
- **Signposting** – Pointing the eye with highlights, arrows, `FlashAround` or a camera move before the important change.
- **Pacing** – Pauses after reveals so the viewer can read and think; slower around the key result.
- **Cognitive load** – How much the viewer must hold in mind at once; keep on-screen text short and remove what is no longer needed.
- **Worked example before generalisation** – A concrete case (3, 4, 5) before the general rule.
- **Visual proof** – A proof carried by the picture, such as rearranging areas, that needs little or no algebra.

---

## Sources

- ManimGL repository, README, `example_scenes.py` and `manimlib/default_config.yml`: https://github.com/3b1b/manim
- ManimGL documentation: https://3b1b.github.io/manim/
- 3Blue1Brown video code: https://github.com/3b1b/videos
- Mayer, R. E. (2009). *Multimedia Learning* (2nd ed.). Cambridge University Press. (Cognitive load and signalling principles.)

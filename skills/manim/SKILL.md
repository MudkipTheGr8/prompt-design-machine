---
name: manim
description: Write, render and check Manim Community Edition animations (math explainers, equations, graphs, diagrams, 3Blue1Brown-style videos) in Python. Use whenever the user asks for a Manim scene, a math or science animation, an animated equation or graph, or an explainer video built in code. Also use when the Prompt Design Machine writes a prompt for that kind of task.
---

# Manim (Community Edition)

Manim is a Python library for precise, programmatic animation: equations, graphs, geometry, diagrams and explainer videos. This skill targets **Manim Community Edition (ManimCE) 0.22.x** (`pip install manim`, `from manim import *`), checked against the docs in December 2026. If the user runs another version, check `manim --version` and the changelog before relying on a flag.

**Do not mix it up with ManimGL** (3Blue1Brown's own fork, `pip install manimgl`, `from manimlib import *`). The two have different APIs and code for one will not run on the other. If the user's code imports `manimlib`, say so and ask which one they use.

## 1. Workflow

Follow these steps every time you build a scene.

1. **Plan the beats.** Write the storyboard as a numbered list of beats (what appears, what moves, what the viewer should understand, roughly how many seconds). One idea per beat. Get the math right before you animate it.
2. **Check the setup.** Run `manim --version` (or `uv run manim --version`). Run `manim checkhealth` if anything fails. Know whether LaTeX is installed: `Tex` and `MathTex` need it. Without LaTeX, use `Text`, `MarkupText`, or `MathTypst` (needs `manim[typst]`).
3. **Write one file, one `Scene` subclass per shot.** Short scenes render faster, fail in a smaller place and are easier to re-cut.
4. **Render a draft at low quality:** `manim -ql scene.py SceneName`. Fix errors first.
5. **Look at the result before you call it done.** Save stills with `manim -ql -s scene.py SceneName` (last frame) or pull frames from the draft video, for example `ffmpeg -ss 3.5 -i media/videos/scene/480p15/SceneName.mp4 -frames:v 1 check.png`, and view them. Check for text running off the frame, overlapping labels, unreadable contrast, objects left behind from earlier beats, and wrong math.
6. **Render the final** at the quality asked for: `-qh` (1080p60) by default, `-qk` for 4K. Report the output path.

If you cannot run code (no shell, or Manim is not installed), say so plainly, hand over the complete script and the exact render command, and list what the user should check in the output.

## 2. Command line (0.22)

| Need | Command |
|---|---|
| Draft, then open the file | `manim -pql scene.py SceneName` |
| Quality presets | `-ql` 854×480 15 fps · `-qm` 1280×720 30 fps · `-qh` 1920×1080 60 fps · `-qp` 2560×1440 60 fps · `-qk` 3840×2160 60 fps |
| Last frame only, as PNG | `-s` (same as `--format png`) |
| Output type | `--format mp4` (default video), `gif`, `webm`, `mov`, `png`, `png-sequence` |
| Transparent background | `-t` with `--format mov` or `webm` (MP4 cannot hold alpha) |
| Custom size (vertical video) | `-r 1080,1920` |
| Frame rate | `--fps 30` |
| Render part of a scene | `-n 3,6` (animations 3 to 6) |
| Every scene in the file | `-a` |
| Clear the partial-movie cache | `manim cache clear` |

Version 0.22 changed the CLI: `--format` replaced `-g`, `-i`, `--save_pngs` and `--write_to_movie`; `-f` now means "show in file browser"; `--flush_cache` became `manim cache clear`; the `[ffmpeg]` config section became `[media]`. Do not use the old flags.

Output goes to `media/videos/<file>/<quality>/<SceneName>.mp4` and stills to `media/images/<file>/<SceneName>_ManimCE_v<version>.png`. GIFs also carry the version suffix.

## 3. Scene skeleton

```python
from manim import *

class SquareToCircle(Scene):
    def construct(self):
        title = Text("Square to circle", font_size=40).to_edge(UP)
        square = Square(side_length=2, color=BLUE, fill_opacity=0.5)
        circle = Circle(radius=1, color=YELLOW, fill_opacity=0.5)

        self.play(Write(title))
        self.play(Create(square))
        self.play(ReplacementTransform(square, circle), run_time=1.5)
        self.wait(1)
        self.play(FadeOut(circle, title))
```

- Everything happens in `construct`. `self.add` shows instantly; `self.play` animates; `self.wait(t)` holds (and lets updaters run).
- Scene types: `Scene` (2D), `MovingCameraScene` (pan and zoom with `self.camera.frame.animate`), `ZoomedScene` (inset magnifier), `ThreeDScene` (3D camera).

## 4. Coordinates and layout

- The default frame is 8 units tall and about 14.2 units wide (16:9), centred on `ORIGIN`. Directions: `UP`, `DOWN`, `LEFT`, `RIGHT`, and diagonals `UL`, `UR`, `DL`, `DR`.
- Place things relative to each other, not with hard-coded coordinates: `next_to(obj, RIGHT, buff=0.3)`, `to_edge(UP)`, `to_corner(UL)`, `move_to(obj)`, `align_to(obj, LEFT)`, `shift(2*LEFT)`.
- Group with `VGroup(a, b, c)` and lay out with `.arrange(DOWN, buff=0.4, aligned_edge=LEFT)` or `.arrange_in_grid(rows, cols)`. `VGroup` only takes vector mobjects; use `Group` when an `ImageMobject` is involved.
- Keep a safe margin: nothing important closer than about 0.5 units to the edge. Use `.scale_to_fit_width(config.frame_width - 1)` for long equations.
- Draw order: `set_z_index(n)` puts a mobject in front.

## 5. Text and math

| Class | Use | Needs |
|---|---|---|
| `Text("...")` | Plain text, any installed font (`font="..."`) | Pango (bundled) |
| `MarkupText("<b>bold</b> <span fgcolor='#FFFF00'>hi</span>")` | Mixed styles in one line | Pango |
| `Tex(r"...")` | LaTeX text mode | LaTeX |
| `MathTex(r"...")` | LaTeX math mode | LaTeX |
| `Typst`, `MathTypst` | Typst text and math (0.21+) | `pip install "manim[typst]"` |
| `Code(code_string=..., language="python")` | Syntax-highlighted code | Pygments; colours come from `formatter_style` (0.21+) |
| `DecimalNumber`, `Integer`, `Variable` | Numbers that change during an animation | — |

- Always use raw strings for LaTeX: `MathTex(r"\frac{a}{b}")`.
- To colour or move part of an equation, split it into pieces: `MathTex("a^2", "+", "b^2", "=", "c^2")` and index `eq[0]`, or use `substrings_to_isolate=["a", "b"]` with `set_color_by_tex`. Double braces `{{ }}` also split a string.
- To morph one equation into the next while matching terms, use `TransformMatchingTex(eq1, eq2)` (or `TransformMatchingShapes` for anything else).
- Font sizes: `font_size=48` is the default for `Text`; keep body text at 28 to 36 and titles at 40 to 56 for a 1080p video.

## 6. Shapes, graphs and diagrams

- Shapes: `Dot`, `Line`, `Arrow`, `DoubleArrow`, `DashedLine`, `Circle`, `Ellipse`, `Arc`, `Square`, `Rectangle`, `RoundedRectangle`, `Polygon`, `RegularPolygon`, `Triangle`, `Angle`, `RightAngle`, `Brace` (with `.get_text()` / `BraceLabel`), `SurroundingRectangle`, `BackgroundRectangle`.
- Style: `color=`, `fill_color=`, `fill_opacity=`, `stroke_width=`, `set_color_by_gradient(...)`. Named colours include `BLUE`, `BLUE_E` (darker) to `BLUE_A` (lighter), `YELLOW`, `GREEN`, `RED`, `TEAL`, `GOLD`, `PURPLE`, `GREY`, `WHITE`. Hex strings like `"#58C4DD"` work too.
- Graphs: `Axes(x_range=[-3, 3, 1], y_range=[-1, 9, 2], axis_config={"include_numbers": True})`, then `axes.plot(lambda x: x**2, color=YELLOW)`, `axes.get_axis_labels(x_label="x", y_label="f(x)")`, `axes.get_area(graph, x_range=[0, 2])`, `axes.get_riemann_rectangles(...)`, `axes.c2p(x, y)` to place things at data coordinates. Also `NumberPlane`, `NumberLine`, `ComplexPlane`, `PolarPlane`, `BarChart`.
- Graph theory: `Graph(vertices, edges, layout="circular")`.
- Images and SVGs: `ImageMobject("file.png")`, `SVGMobject("file.svg")`.

## 7. Animations

- Appear and disappear: `Create`, `Write`, `DrawBorderThenFill`, `FadeIn(obj, shift=UP)`, `GrowFromCenter`, `GrowArrow`, `SpinInFromNothing`, `FadeOut`, `Uncreate`, `Unwrite`.
- Change: `Transform(a, b)` (keeps `a` on screen, shaped like `b`), `ReplacementTransform(a, b)` (replaces `a` with `b`; usually what you want), `FadeTransform`, `TransformMatchingTex`, `MoveToTarget`.
- Emphasis: `Indicate`, `Circumscribe`, `Flash`, `Wiggle`, `FocusOn`, `ApplyWave`.
- Motion: `obj.animate.shift(RIGHT).scale(0.5).set_color(RED)` animates any method chain. For real rotation use `Rotate(obj, angle=PI)`, because `.animate.rotate` interpolates straight from start to end and can squash shapes. Use `MoveAlongPath(dot, path)` to follow a curve.
- Timing: `run_time=2`, `rate_func=smooth` (default), `linear`, `there_and_back`, `rush_into`, `rush_from`, and the easing curves in `rate_functions` (for example `rate_func=rate_functions.ease_in_out_sine`). Run things together with several arguments in one `self.play(...)`, or stagger with `LaggedStart(*anims, lag_ratio=0.2)`, `AnimationGroup`, `Succession`.
- Values that drive the picture: `t = ValueTracker(0)`, then `always_redraw(lambda: ...)` or `obj.add_updater(lambda m: m.move_to(axes.c2p(t.get_value(), f(t.get_value()))))`, then `self.play(t.animate.set_value(3), run_time=3)`. Remove updaters with `clear_updaters()` when the beat ends. From 0.20, `obj.always.next_to(other, UP)` is a short way to keep one object attached to another.

## 8. Camera and 3D

- Pan and zoom (in a `MovingCameraScene`): `self.play(self.camera.frame.animate.scale(0.5).move_to(dot))`. Save and restore with `self.camera.frame.save_state()` and `Restore(self.camera.frame)`.
- 3D (in a `ThreeDScene`): `self.set_camera_orientation(phi=70*DEGREES, theta=-45*DEGREES)`, `ThreeDAxes()`, `Surface(lambda u, v: axes.c2p(u, v, f(u, v)), u_range=..., v_range=..., resolution=(24, 24))`, `Sphere`, `Cube`, `Prism`, `Arrow3D`. `self.begin_ambient_camera_rotation(rate=0.2)` and `self.move_camera(phi=..., theta=..., run_time=...)` for camera moves. Keep titles flat on screen with `self.add_fixed_in_frame_mobjects(title)`.
- 3D renders slowly in the default Cairo renderer; draft at `-ql` with lower surface resolution.

## 9. Configuration

- In code, before the scene class: `config.background_color = "#1e1e1e"`, `config.frame_rate = 30`, `config.pixel_width = 1080`, `config.pixel_height = 1920`. For a vertical video also set `config.frame_width` and `config.frame_height` (for example 4.5 and 8) so the frame shape matches.
- Or in a `manim.cfg` file beside the script, under `[CLI]`.
- Video encoding settings live in the `[video_encoder]` section (0.22+), or use `--video-codec` and `--pixel-format` on the command line.

## 10. Explainer craft

- One new idea per beat; build on what is already on screen instead of clearing it.
- Keep a consistent colour for each concept across the whole video (for example, `a` is always blue).
- Give the viewer time: `self.wait(0.5)` to `self.wait(2)` after each reveal, longer after a key result.
- Move the eye on purpose: introduce a new element near where the viewer is already looking, and use `Indicate` or a `SurroundingRectangle` to point.
- Prefer transforming one expression into the next over fading out and in; it shows the reasoning.
- Narration is optional. The third-party `manim-voiceover` plugin can sync speech to animations; mention it only if the user wants voice.

## 11. Common errors

| Symptom | Fix |
|---|---|
| `LaTeX error converting to dvi`, or `latex` not found | Install LaTeX (MiKTeX on Windows, MacTeX on macOS, TeX Live on Linux) or switch to `Text` / `MathTypst`. On MiKTeX, allow it to install missing packages automatically. |
| `ModuleNotFoundError: manimlib` or `manim` | Wrong library or wrong environment; ManimCE is `from manim import *`. With uv, run through `uv run manim ...`. |
| `TypeError` adding an image to a `VGroup` | Use `Group` for `ImageMobject`. |
| An object stays on screen after a `Transform` | You transformed into a copy; use `ReplacementTransform`, or fade out the original. |
| Updater does nothing | Updaters only run during `play` or `wait`; also check it was not removed. |
| Shapes squash while rotating | Use `Rotate` instead of `.animate.rotate`. |
| Unknown option `-i` or `-g` | Version 0.22 removed them; use `--format gif` or `--format png-sequence`. |
| Text looks wrong or falls back to another font | The font is not installed on the system; pick an installed one or install it. |

## 12. Installing Manim (for the user)

The recommended route is `uv`:

- **Windows:** `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`, then `uv python install`, then `uv init manimations`, `cd manimations`, `uv add manim`. If it asks for Microsoft Visual C++, install the C++ Build Tools ("Desktop development with C++") and run `uv add manim` again. LaTeX is optional: MiKTeX.
- **macOS:** install uv (`curl -LsSf https://astral.sh/uv/install.sh | sh`), `brew install cairo pkg-config`, then the same `uv init` and `uv add manim`. LaTeX: MacTeX.
- **Linux:** install uv, then the build packages (Debian/Ubuntu: `build-essential python3-dev libcairo2-dev libpango1.0-dev`), then `uv add manim`. LaTeX: TeX Live.
- Check with `uv run manim checkhealth`. Python 3.11 or newer is required.
- Plain `pip install manim` inside a virtual environment also works.

Sources: Manim Community documentation (https://docs.manim.community), its 0.20, 0.21 and 0.22 changelogs, and the manim package on PyPI (https://pypi.org/project/manim).

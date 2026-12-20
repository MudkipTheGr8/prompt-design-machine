---
name: manimgl
description: Write, render and check animations with ManimGL, 3Blue1Brown's own Manim (github.com/3b1b/manim, from manimlib import *), for math explainers, equations, graphs, proofs and diagrams. Use whenever the user asks for a Manim scene, a 3Blue1Brown-style video, or a math or science animation built in code, and when the Prompt Design Machine writes a prompt for that kind of task.
---

# ManimGL (3Blue1Brown's Manim)

ManimGL is the animation engine Grant Sanderson writes and uses for 3Blue1Brown videos: https://github.com/3b1b/manim. It is imported with `from manimlib import *` and run with the `manimgl` command. This skill was checked against the repository's `master` branch as of September 2026 (it reports itself as v1.7.2) by rendering every pattern below.

**It is not Manim Community Edition.** The community fork is `pip install manim` and `from manim import *`; its API and command line are different, and code for one will not run on the other. Never mix them. If the user's code imports `manim` rather than `manimlib`, say so and ask which they want.

## 1. Workflow

1. **Plan the beats.** Write a numbered storyboard: what appears, what changes, the one idea the viewer should take away, and roughly how many seconds. Get the maths right before animating it.
2. **Check the setup.** `manimgl --version`. Know whether LaTeX works: `Tex` and `TexText` need it. Without LaTeX, use `Text`.
3. **Write one file, one `Scene` subclass per shot**, with descriptive names.
4. **Develop interactively when a window is available.** `manimgl scene.py SceneName` opens a live window. Put `self.embed()` at the point you are working on (or run with `-e <line number>`) to drop into an IPython shell where `play(...)`, `add(...)`, `wait()` work directly. Inside it, copy lines and run `checkpoint_paste()` to re-run just that block, `undo()` and `redo()` to step back, and `reload()` to re-run the file after editing it. The window stays live while the shell is open: hold `f` and move the mouse to pan, hold `d` to rotate in 3D, scroll to zoom, and press `r` to reset the view.
5. **Render a draft to a file:** `manimgl scene.py SceneName -w -l`. Fix errors first.
6. **Look at the result.** Save the last frame with `-s -w` (writes a PNG), or pull a frame: `ffmpeg -ss 3 -i videos/SceneName.mp4 -frames:v 1 check.png`, and view it. Check for text off the frame, overlaps, low contrast, leftover objects from earlier beats, and wrong maths.
7. **Render the final** with `-w --hd` (1920×1080) or `-w --uhd` (4K) and report the path.

If you cannot run code or open a window, say so, hand over the complete script and exact commands, and list what the user should check.

## 2. Command line

| Need | Flag |
|---|---|
| Preview in a live window | `manimgl scene.py SceneName` (no flags) |
| Write a video file | `-w` (add `-o` to open it when done) |
| Last frame only | `-s` (with `-w`, saves a PNG; `-so` saves and opens it) |
| Quality | `-l` 854×480 · `-m` 1280×720 · `--hd` 1920×1080 · `--uhd` 3840×2160 (default is 1920×1080) |
| Custom size or frame rate | `-r 1080x1920` (note the `x`) · `--fps 60` (default 30) |
| GIF | `-w -i` |
| Transparent background | `-w -t` (writes `.mov`) |
| Start at animation n (or n to m) | `-n 5` or `-n 3,6` |
| Every scene in the file | `-a` |
| Interactive shell at a line | `-e 42` |
| Slide-show mode (waits pause until space or right arrow) | `-p` |
| Fullscreen window | `-f` |
| Output file name or folder | `--file_name name` · `--video_dir path` |
| Background colour | `-c "#1C1C1C"` |
| Clear the Tex and Text cache | `--clear-cache` |

Videos are written to `videos/<SceneName>.mp4` under the working folder by default (change it in `custom_config.yml`).

## 3. Scene skeleton

```python
from manimlib import *

class SquareToCircle(Scene):
    def construct(self):
        title = Text("Square to circle", font_size=40).to_edge(UP)
        square = Square(side_length=2).set_fill(BLUE, 0.5)
        circle = Circle(radius=1).set_fill(YELLOW, 0.5).set_stroke(YELLOW)

        self.play(Write(title))
        self.play(ShowCreation(square))
        self.play(ReplacementTransform(square, circle), run_time=1.5)
        self.wait()
        self.play(FadeOut(circle), FadeOut(title))
```

- `self.add` shows at once, `self.play` animates, `self.wait(t)` holds and lets updaters run.
- `Scene` covers 2D and 3D: every scene has a camera frame at `self.frame`. `InteractiveScene` adds mouse selection and dragging in the window (3Blue1Brown's default for new work). `ThreeDScene` is a `Scene` with 3D-friendly defaults.

## 4. Coordinates and layout

- The frame is 8 units tall (`FRAME_HEIGHT`) and about 14.2 wide (`FRAME_WIDTH`), centred on `ORIGIN`. Directions: `UP`, `DOWN`, `LEFT`, `RIGHT`, `IN`, `OUT`, `UL`, `UR`, `DL`, `DR`. Spacing constants: `SMALL_BUFF` 0.1, `MED_SMALL_BUFF` 0.25, `MED_LARGE_BUFF` 0.5, `LARGE_BUFF` 1.
- Place relatively: `next_to(obj, RIGHT, buff=0.3)`, `to_edge(UP)`, `to_corner(UL)`, `move_to(obj)`, `align_to(obj, LEFT)`, `shift(2 * LEFT)`, `set_width(FRAME_WIDTH - 1)`.
- Group with `VGroup(...)` and lay out with `.arrange(DOWN, buff=0.5)` or `.arrange_in_grid(rows, cols)`; `obj.get_grid(rows, cols)` makes copies in a grid.
- Keep about 0.5 units of margin. `set_backstroke(width=5)` puts a dark outline behind text so it reads over busy backgrounds.
- Angles: use `DEG` (`90 * DEG`) or radians (`PI`, `TAU`).

## 5. Text and math

| Class | Use |
|---|---|
| `Tex(R"a^2 + b^2 = c^2")` | LaTeX **maths mode** by default (this differs from Manim CE). Use `R"..."` raw strings. |
| `TexText("Width = 0.00")` | LaTeX text mode; use `$...$` inside for maths. |
| `Text("...", font="Consolas", font_size=48)` | Plain text with system fonts, no LaTeX needed. Styling maps: `t2c` (colour), `t2f` (font), `t2s` (slant), `t2w` (weight). |
| `DecimalNumber`, `Integer` | Numbers; animate with `ChangeDecimalToValue` or `CountInFrom`. |
| `IntegerMatrix`, `DecimalMatrix`, `Matrix` | Matrices. |

- **Colour parts with `t2c`:** `Tex("a^2 + b^2 = c^2", t2c={"a": BLUE, "b": YELLOW, "c": TEAL})`.
- **Index by substring:** `eq["c^2"]`, `eq[R"\pi"]`, or a regex `eq[re.compile(r"\w\^2")]`. If a piece is drawn out of order (sums, fractions), pass `isolate=[R"\infty"]` and prefer `{a \over b}` to `\frac`.
- **Live numbers inside text:** `num = label.make_number_changeable("0.00")`, then `num.f_always.set_value(square.get_width)`.
- **Morph equations:** `TransformMatchingStrings(eq1, eq2, matched_keys=["a^2", "b^2"], key_map={"+": "-"}, path_arc=90 * DEG)`. Use `TransformMatchingShapes` for anything else.
- `font_size=48` is the default; for 1080p, titles 48 to 60, body 32 to 40, labels 24 to 30.
- To use LaTeX without the many packages the default preamble loads, set `tex: template: "basic"` in a `custom_config.yml`.

## 6. Shapes, graphs and 3D objects

- Shapes: `Dot`, `GlowDot`, `Line`, `DashedLine`, `Arrow`, `Vector`, `Circle`, `Ellipse`, `Arc`, `Square`, `Rectangle`, `RoundedRectangle`, `Polygon`, `RegularPolygon`, `Triangle`, `Brace` (with `.get_tex("w")` or `.get_text(...)`), `SurroundingRectangle`, `BackgroundRectangle`, `Checkmark`, `Exmark`.
- Style with methods: `set_fill(color, opacity)`, `set_stroke(color, width, opacity)`, `set_color`, `set_opacity`, `set_submobject_colors_by_gradient(BLUE, GREEN)`. Colours: `BLUE`, `BLUE_A` (light) to `BLUE_E` (dark), `TEAL`, `GREEN`, `YELLOW`, `GOLD`, `RED`, `MAROON`, `PURPLE`, `PINK`, `GREY`, `WHITE`, or hex strings.
- Coordinate systems: `Axes((-3, 10), (-1, 8), height=6, width=10)`, `axes.add_coordinate_labels()`, `NumberPlane((-10, 10), (-5, 5))`, `ComplexPlane()`, `NumberLine`, `ThreeDAxes()`.
- On axes: `axes.get_graph(f, color=BLUE)` (with `use_smoothing=False` for corners, `discontinuities=[3]` for jumps), `axes.get_graph_label(graph, "\\sin(x)")`, `axes.c2p(x, y)` and `axes.p2c(point)`, `axes.i2gp(x, graph)` (point on a graph), `axes.get_h_line`, `axes.get_v_line`, `axes.get_area_under_graph(graph, (0, 2))`, `axes.get_riemann_rectangles(graph, (0, 2), dx=0.5)`. `ImplicitFunction(f)` draws f(x, y) = 0.
- Whole-plane maps: `grid.animate.apply_matrix([[1, 1], [0, 1]])`, `apply_complex_function(lambda z: z**2)` (on a `NumberPlane` or `ComplexPlane`, call `prepare_for_nonlinear_transform()` first), `apply_function(...)`.
- 3D: `Sphere`, `Torus`, `Cube`, `Prism`, `Cylinder`, `ParametricSurface(lambda u, v: ..., u_range=(-1, 1), v_range=(-1, 1), resolution=(32, 32))`, `TexturedSurface(surface, "day.jpg", "night.jpg")`, `SurfaceMesh(surface)`. The light is `self.camera.light_source`.
- Images and vectors: `ImageMobject("file.png")`, `SVGMobject("file.svg")`.

## 7. Animations

- In: `ShowCreation` (draw outlines; this is ManimGL's name, not `Create`), `Write`, `DrawBorderThenFill`, `FadeIn(obj, shift=UP)` or `FadeIn(obj, scale=0.5)`, `GrowFromCenter`, `GrowArrow`.
- Out: `FadeOut(obj, shift=DOWN)`, `Uncreate`.
- Change: `ReplacementTransform(a, b)` (usually what you want), `Transform(a, b)` (a stays the on-screen object), `TransformFromCopy(a, b)` (a stays, a copy becomes b), `FadeTransform`, `TransformMatchingStrings`, `TransformMatchingShapes`, `MoveToTarget`.
- Emphasis: `Indicate`, `FlashAround`, `Flash`, `CircleIndicate`, `ShowPassingFlash`, `WiggleOutThenIn`, `FocusOn`.
- Motion: `obj.animate.shift(RIGHT).scale(0.5).set_color(RED)` animates a method chain. `Rotate(obj, PI / 2)` for real rotation; `MoveAlongPath(dot, path)` to follow a curve.
- Groups of animations: several in one `self.play(...)`; `LaggedStart(*anims, lag_ratio=0.2)`; `LaggedStartMap(FadeOut, group, shift=RIGHT)`; `AnimationGroup`; `Succession`.
- Timing: `run_time=2`, `rate_func=smooth` (default), `linear`, `there_and_back`, `there_and_back_with_pause`, `rush_into`, `rush_from`, `double_smooth`, `overshoot`, `lingering`, `wiggle`.
- Updaters: `ValueTracker(0)` plus `tracker.animate.set_value(3)`; `always_redraw(Brace, square, UP)` or `always_redraw(lambda: ...)`; `label.always.next_to(brace, UP)`; `number.f_always.set_value(square.get_width)`; `obj.add_updater(lambda m, dt: m.rotate(dt))` for time-based motion. Remove with `clear_updaters()`.

## 8. Camera

- `self.frame` is a mobject: `self.play(self.frame.animate.scale(0.5).move_to(dot))` zooms in; `self.frame.animate.to_default_state()` returns.
- 3D angles in degrees: `self.frame.reorient(theta, phi)` (for example `reorient(-30, 70)`), animate with `self.frame.animate.reorient(20, 60)`, or `increment_theta`, `increment_phi`. Slow orbit: `self.frame.add_updater(lambda m, dt: m.increment_theta(-0.1 * dt))`.
- Keep titles flat on screen in 3D with `title.fix_in_frame()`.

## 9. Configuration

Create `custom_config.yml` in the folder you run from (3Blue1Brown's own is in github.com/3b1b/videos) to set output folders, image and sound folders, background colour, resolution, frame rate, the TeX template and default fonts. `--config_file path.yml` points at another file.

## 10. Explainer craft

- One idea per beat; build on what is already on screen rather than clearing it.
- Give each concept one colour for the whole video.
- Pause after each reveal (`self.wait()` is 1 s), longer after the key result.
- Point the eye with `FlashAround`, `Indicate` or a camera move before an important change.
- Transform one expression into the next instead of cutting; it shows the reasoning.
- 3Blue1Brown's scene code is public at github.com/3b1b/videos; older videos may need changes to run on current ManimGL.

## 11. Common errors

| Symptom | Fix |
|---|---|
| `ModuleNotFoundError: manimlib` | ManimGL is not installed in this Python environment; activate the right one or install it (section 12). |
| `ModuleNotFoundError: manim` | The code is Manim CE, not ManimGL. Rewrite with `from manimlib import *` and ManimGL names (`ShowCreation`, `Tex` for maths, `self.frame`). |
| `ModuleNotFoundError` for `av`, `wgpu` or `validators` | Run `pip install -r requirements.txt` inside the cloned repository. |
| `LaTeX Error: File 'dsfont.sty' not found` (or `tipa.sty`, `calligra.sty`) | The default TeX preamble needs extra packages. Install them (MiKTeX installs on demand; on Linux add `texlive-fonts-extra`, `texlive-science`, `texlive-latex-extra`, `tipa`) or set `tex: template: "basic"` in `custom_config.yml`. |
| `SVG has no content to measure` on the first `Tex` or `TexText` (seen with MiKTeX on Windows) | A font package is missing; install `cm-super` (MiKTeX Console, or `mpm --install=cm-super`), then run with `--clear-cache`. |
| `Request adapter failed` / `No suitable graphics adapter found` | No usable GPU driver. Update graphics drivers; on a headless Linux server install Mesa's Vulkan drivers and run under `xvfb-run`. |
| `ffmpeg` not found | Install FFmpeg and make sure it is on `PATH`. |
| A Tex substring will not colour or index | Pass it in `isolate=[...]`, or use `\over` instead of `\frac`. |
| Shapes squash while rotating | Use `Rotate` instead of `.animate.rotate`. |

## 12. Installing ManimGL (for the user)

Requirements: Python 3.10 or newer, FFmpeg, a working GPU driver, and LaTeX (optional, for `Tex`). The project recommends installing from the GitHub repository, which is newer than the `manimgl` package on PyPI.

- **Windows:** install FFmpeg (for example `winget install Gyan.FFmpeg`) and MiKTeX (set "install missing packages" to Always). Then:
  ```
  git clone https://github.com/3b1b/manim.git
  cd manim
  python -m venv .venv
  .venv\Scripts\activate
  pip install -e .
  pip install -r requirements.txt
  manimgl example_scenes.py OpeningManimExample
  ```
- **macOS:** `brew install ffmpeg mactex` (or BasicTeX), plus `brew install pkg-config cairo` on Apple Silicon, then the same clone and `pip install -e .`.
- **Linux (Debian/Ubuntu):** `sudo apt install ffmpeg libpango1.0-dev python3-venv texlive-science texlive-fonts-extra texlive-latex-extra`, then the same clone and install.
- With conda: `conda create -n manim python=3.12`, `conda activate manim`, then `pip install -e .` in the clone.
- Quick but older: `pip install manimgl`.

Sources: the ManimGL README, `example_scenes.py`, `manimlib/config.py` and `manimlib/default_config.yml` in https://github.com/3b1b/manim, and the documentation at https://3b1b.github.io/manim/.

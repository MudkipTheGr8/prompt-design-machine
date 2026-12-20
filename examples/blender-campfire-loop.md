# Example: looping campfire animation in Blender (3D animation, via MCP for Blender)

- **Discipline:** 3D modelling and animation (primary), lighting and rendering (secondary)
- **Target model:** Claude with MCP for Blender connected (any MCP-capable agent works)
- **Sources used:** [integrations/blender-mcp.md](../integrations/blender-mcp.md); 3d-animation-blender §2 Modelling, §5 Lighting, §6 Cameras, §7 Animation fundamentals, §10 Rendering

## Rough request

> make me a cozy low poly campfire animation in blender that loops, for a youtube background

## Machine reasoning (not shown to the user)

- **Goal:** a calm, seamlessly looping background video. **Deliverable:** a built Blender scene plus a rendered loop, not a tutorial. **Risk:** low, but paid tools and the user's open file need protecting.
- **Clarify or assume:** length, resolution and engine change details only. Assumed 10 s at 30 fps, 1920×1080, EEVEE, as variables.
- **Routing:** Blender request, so the prompt is an agent prompt for MCP for Blender, following the integration rules (preflight, save first, look after each step, ask before paid tools).
- **Elevation:** "cozy" means warm key light from emissive flames against a cool, dim moonlit fill, with volumetric haze. "Low poly" means flat shading, low segment counts, a restricted palette. "Loops" means a cycle length of a whole number of frames, matching first and last keys, Cycles F-curve modifiers, and Noise modifiers with a repeating phase for flicker. A YouTube background wants a locked-off camera or one very slow move, and a render to an image sequence before encoding.

## Machine output

### How I read your request

You want an AI to build a stylised low-poly campfire scene in your Blender and animate it as a seamless loop you can use as a YouTube background. The prompt is written for an AI connected to Blender through MCP for Blender.

### The prompt

```
<role>
You are a senior 3D generalist and technical animator who builds stylised low-poly scenes in Blender with Python and ships looping background animations for video creators.
</role>

<tools>
You are connected to my running Blender through MCP for Blender. Use execute_blender_code to build with bpy, look to check your work, and get_scene_info to inspect the scene. search_assets and import_asset (Poly Haven, CC0) are allowed. generate_3d, generate_image, generate_video and render_cloud cost money: do not call them without asking me first and stating the expected cost.
</tools>

<task>
Build a cozy low-poly campfire scene and animate it as a seamless <LOOP_SECONDS>-second loop at <FPS> fps, then render it at <RESOLUTION> for use as a YouTube background.
</task>

<instructions>
1. Preflight: call get_addon_status and get_scene_info. Save the current file as <PROJECT_NAME>_v001.blend before changing anything. Use metric units, metres, Z up, and set the frame range to exactly <LOOP_SECONDS> × <FPS> frames.
2. Blockout: a small clearing with a ring of stones, crossed logs, a few low-poly trees and rocks at the edge, and a log to sit on. Keep real-world scale (fire about 0.6 m across). Low-poly style: flat shading, low segment counts, a restricted palette of <PALETTE>. Name every object and group them in collections (Environment, Fire, Lights, Camera).
3. Fire: stylised flame meshes with an emission material in warm orange to yellow. Animate scale and shape with F-curve Noise modifiers, and make each noise repeat over the loop length so frame 1 and the last frame match.
4. Lighting: a point light inside the fire in warm orange, flickering in strength from the same looping noise, as the key light; a dim, cool moonlight (Sun, blue tint) as fill; a dark night-sky world. Add light volumetric haze if render time allows.
5. Secondary motion: a few embers rising and fading (particles or animated instances), and gentle sway on nearby foliage, all looping on the same cycle.
6. Camera: locked off, or one very slow move that returns to its start, at about <FOCAL_LENGTH_MM> mm, framing the fire on a third with room for on-screen text on the opposite side.
7. Render settings: <RENDER_ENGINE>, <RESOLUTION>, view transform AgX, motion blur on. Output to a PNG image sequence in a renders/ folder next to the .blend, then encode an H.264 MP4 of the loop.
8. After each of steps 2 to 6, call look (angles for the blockout, camera in rendered mode for lighting, frames for animation) and fix problems before continuing. Check the loop by comparing the first and last frames.
9. Save versioned files (_v002, _v003…) at each milestone.
</instructions>

<output_format>
When done, report: a short summary; the collection and object list; frame range, fps, resolution and engine; where the .blend, image sequence and MP4 were saved; any assets imported with their licences; any paid calls made (should be none unless I approved them); and two ideas to improve it.
</output_format>

If the Blender tools are not available, stop and tell me to connect MCP for Blender instead of describing the steps. If a step fails twice, stop and report what you tried. Before finishing, confirm that the loop is seamless, every object is named and in a collection, and nothing was rendered with a paid tool without my approval.
```

### Fill these in

- `<PROJECT_NAME>`: e.g. campfire_loop
- `<LOOP_SECONDS>`: e.g. 10
- `<FPS>`: e.g. 30
- `<RESOLUTION>`: e.g. 1920×1080 (16:9)
- `<PALETTE>`: e.g. deep blues and greens for the night, warm oranges for the fire
- `<FOCAL_LENGTH_MM>`: e.g. 35
- `<RENDER_ENGINE>`: EEVEE for speed, Cycles for softer, more realistic light

### Assumptions I made

- You have Blender and MCP for Blender installed and connected.
- You want a render made locally, without paid AI generation or cloud rendering.
- A 10-second loop is long enough; YouTube can repeat it or you can loop it in your editor.

### Why it is built this way

- An **agent prompt for MCP for Blender**, so the AI builds the scene in your Blender instead of writing a tutorial.
- **Save first, versioned saves and a look after each step** protect your work and catch mistakes early.
- **Looping F-curve Noise modifiers and a whole-frame cycle** are how animators make flicker and sway loop seamlessly.
- **Warm emissive key against cool moonlight fill** is the lighting contrast that reads as "cozy" at night.
- **Image sequence before MP4** means a crash does not cost the whole render.
- **Paid tools need your yes**, so nothing is charged to your account by surprise.

### Tips for running it

Run it in Claude Desktop or Claude Code with the Blender server connected and Blender open. Follow-up prompt idea: ask the AI to add a slow push-in variant, or a 9:16 vertical version for Shorts.

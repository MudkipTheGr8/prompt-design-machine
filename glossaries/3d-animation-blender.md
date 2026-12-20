# 3D Modelling, Animation and Blender Glossary

A working dictionary for writing prompts about 3D scenes, rendering and animation, with Blender's own names for things. Definitions are in our own words, grounded in the sources at the end. Blender changes quickly: where a term depends on the version, the version is named, and prompts should say which Blender version the user runs.

**How to use it in prompts:** swap the user's everyday words for these terms ("make it smooth" becomes a Subdivision Surface modifier plus Shade Auto Smooth; "make it move nicely" becomes eased Bezier keyframes tuned in the Graph Editor). When the prompt will run through MCP for Blender, also follow [`integrations/blender-mcp.md`](../integrations/blender-mcp.md).

## Contents

1. [Scene, units and organisation](#1-scene-units-and-organisation)
2. [Modelling and topology](#2-modelling-and-topology)
3. [Modifiers and Geometry Nodes](#3-modifiers-and-geometry-nodes)
4. [UVs, materials and shading](#4-uvs-materials-and-shading)
5. [Lighting and world](#5-lighting-and-world)
6. [Cameras and composition](#6-cameras-and-composition)
7. [Animation fundamentals](#7-animation-fundamentals)
8. [Rigging and character animation](#8-rigging-and-character-animation)
9. [Simulation and effects](#9-simulation-and-effects)
10. [Rendering and output](#10-rendering-and-output)
11. [Python scripting (bpy)](#11-python-scripting-bpy)
12. [Pipeline and file formats](#12-pipeline-and-file-formats)

---

## 1. Scene, units and organisation

- **Scene** – A container for objects, settings, frame range and render settings. A `.blend` file can hold several.
- **Object vs data (mesh) block** – The object holds the transform (location, rotation, scale); the data block holds the geometry. Several objects can share one data block (linked duplicates, Alt+D).
- **Collection** – A named group of objects shown in the Outliner, used for organising, hiding and instancing.
- **Outliner** – The tree view of everything in the file.
- **Origin** – The object's pivot point; where it rotates and scales from.
- **3D cursor** – A movable point used as a placement and pivot reference.
- **Units and scale** – Blender defaults to metric, 1 unit = 1 metre, Z axis up. Real-world scale matters for lighting falloff, physics and depth of field.
- **Apply transforms** – Baking rotation and scale into the mesh (Ctrl+A) so modifiers, physics and rigging behave predictably. Unapplied scale is a classic source of bugs.
- **Modes** – Object, Edit, Sculpt, Vertex Paint, Weight Paint, Texture Paint and Pose mode, each with its own tools.
- **Workspace** – A preset screen layout for a task (Layout, Modeling, Shading, Animation, Rendering, Scripting).

## 2. Modelling and topology

- **Vertex, edge, face** – The elements of a mesh.
- **Quad, triangle, n-gon** – Faces with four, three and more than four sides. Quads subdivide and deform cleanly; n-gons are fine on flat, static surfaces.
- **Topology / edge flow** – How the faces are arranged; good edge flow follows the form and the way it will deform.
- **Edge loop / edge ring** – A connected line of edges / a band of parallel edges across faces.
- **Extrude, inset, bevel, loop cut, knife** – Core edit-mode operations.
- **Box modelling vs poly modelling** – Starting from a primitive and refining / building face by face.
- **Hard-surface modelling** – Mechanical and man-made objects with crisp edges, usually using bevels, booleans and support loops.
- **Support (holding) edges** – Extra loops near an edge that keep it tight under subdivision.
- **Sculpting** – Shaping dense meshes with brushes, often with Dyntopo or Multiresolution.
- **Retopology** – Rebuilding a clean, animatable low-density mesh over a sculpt or scan.
- **Low-poly / high-poly** – Light game or stylised meshes / dense detailed meshes, often baked down to the low-poly as normal maps.
- **Normals** – Directions faces point; flipped normals render black or inside-out. Recalculate with Shift+N.
- **Shade Smooth / Shade Flat / Shade Auto Smooth** – Smooth or faceted shading. From Blender 4.1 auto smooth is a "Smooth by Angle" modifier rather than a mesh setting.
- **Manifold (watertight)** – Every edge shared by exactly two faces; required for 3D printing and reliable booleans.
- **Blockout** – A rough, simple-shape version of a scene used to settle scale, layout and camera before detail.

## 3. Modifiers and Geometry Nodes

- **Modifier stack** – Non-destructive operations applied top to bottom; order matters.
- **Subdivision Surface** – Smooths and densifies a mesh (Catmull-Clark). Viewport and render levels are set separately.
- **Mirror, Array, Solidify, Bevel, Boolean, Decimate, Screw, Curve, Shrinkwrap, Displace** – Common modifiers for symmetry, repetition, thickness, rounded edges, cutting, reducing, lathing, bending along a curve, snapping to a surface and height mapping.
- **Apply modifier** – Makes the result permanent mesh data.
- **Geometry Nodes** – A node-based modifier for procedural modelling, scattering and instancing.
- **Instancing** – Many copies sharing one data block, cheap to render (scattered trees, rocks).
- **Simulation zone** – A Geometry Nodes region that carries state from frame to frame (since Blender 3.6), for custom simulations.

## 4. UVs, materials and shading

- **UV map / UV unwrapping** – Flattening a mesh's surface into 2D so a texture can be placed on it. Seams mark where it is cut.
- **Smart UV Project** – Automatic unwrapping, fine for hard-surface and bakes.
- **Texel density** – Texture pixels per unit of surface; keep it consistent across assets.
- **Shader Editor / node tree** – The graph that defines a material.
- **Principled BSDF** – Blender's main physically based shader (Base Color, Metallic, Roughness, Normal, Transmission, Emission, Subsurface, Coat, Sheen). Reworked in Blender 4.0.
- **PBR (physically based rendering) workflow** – Metallic-roughness texture sets: base colour (albedo), metallic, roughness, normal, ambient occlusion, height.
- **Normal map / bump map / displacement** – Fake surface detail by tilting shading / by a height image / real geometric movement.
- **Colour space** – Base colour textures are sRGB; data maps (roughness, metallic, normal) must be set to Non-Color.
- **Emission** – Material that gives off light; in Cycles it lights the scene.
- **Procedural texture** – Generated by nodes (Noise, Voronoi, Wave) instead of an image.
- **Baking** – Rendering lighting or high-poly detail into image textures.

## 5. Lighting and world

- **Light types** – Point, Sun (parallel rays, strength in irradiance), Spot (cone) and Area (soft, sized).
- **Watts and exposure** – Point, spot and area lights are set in watts; Sun in W/m². Real-world scale keeps values plausible.
- **Three-point lighting** – Key, fill and rim (back) lights.
- **HDRI / world lighting** – An environment image that lights and reflects into the scene; Poly Haven is a free CC0 source.
- **Light linking** – Limiting a light to chosen objects (added for Cycles in Blender 4.0).
- **Volumetrics** – Fog and light shafts from a volume shader.
- **Shadow catcher** – A surface that shows only shadows, for compositing renders onto footage or photos.

## 6. Cameras and composition

- **Focal length** – In millimetres; short (wide, 18–24 mm) exaggerates depth, long (85 mm+) compresses it.
- **Sensor size** – Combined with focal length, sets the field of view.
- **Depth of field (DoF)** – Focus distance and f-stop; a low f-stop blurs the background.
- **Orthographic camera** – No perspective; used for isometric and technical views.
- **Track To / Damped Track constraint** – Keeps the camera aimed at a target.
- **Follow Path constraint** – Moves the camera along a curve, for fly-throughs.
- **Camera rig moves** – Dolly, truck, pedestal, pan, tilt, orbit (turntable).
- **Turntable** – An object or camera rotating 360° for a product or model showcase, usually a seamless loop.
- **Rule of thirds, leading lines, headroom** – Composition guides; Blender's camera can show composition overlays.

## 7. Animation fundamentals

- **Frame rate (fps) and frame range** – Playback speed (24 fps film, 30 or 60 for web and games) and the start and end frames.
- **Keyframe** – A stored value at a frame (location, rotation, scale or almost any property: press I over it).
- **Interpolation** – How values move between keys: Constant (stepped), Linear, Bezier (default, eased).
- **Easing** – Ease in and ease out (slow in and slow out) at the start and end of a move.
- **Timeline, Dope Sheet, Graph Editor** – Playback and frame range / key timing across objects / editing F-curves and their handles.
- **F-curve** – The curve of one animated property over time.
- **F-curve modifiers** – Procedural changes to a curve: Cycles (repeat for loops), Noise (jitter, flicker, camera shake), Generator, Stepped.
- **Action** – A reusable block of animation data. From Blender 4.4, **slotted actions** let one action animate several data blocks.
- **NLA (Non-Linear Animation) Editor** – Layers, blends and sequences actions as strips.
- **Driver** – A property controlled by an expression or another property (a wheel's rotation driven by its distance travelled).
- **Shape keys** – Stored deformations of a mesh blended by value; used for facial expressions and corrective shapes.
- **Motion path** – A visible trail of an object's or bone's movement, for checking arcs.
- **Seamless loop** – Last frame flows into the first; match the first and last keys and make the cycle length a whole number of frames.
- **Principles of animation** – Thomas and Johnston's twelve: squash and stretch, anticipation, staging, straight-ahead and pose-to-pose, follow-through and overlapping action, slow in and slow out, arcs, secondary action, timing, exaggeration, solid drawing, appeal.
- **Blocking, splining, polish** – Animation passes: key poses on stepped keys / converting to smooth curves / fine detail.

## 8. Rigging and character animation

- **Armature / bone** – The skeleton object and its bones.
- **Rest pose / Pose mode** – The neutral bind pose / where bones are posed and keyed.
- **Parenting with automatic weights** – Binds a mesh to an armature and estimates vertex weights.
- **Skinning / weight painting** – How strongly each bone moves each vertex.
- **Vertex group** – A named set of vertices with weights; one per deforming bone.
- **FK and IK** – Forward kinematics (rotate each bone down the chain) / inverse kinematics (move an end target and solve the chain).
- **Pole target** – Controls the bend direction of an IK chain (knee or elbow).
- **Constraints** – Copy Rotation, Child Of, Limit Rotation, Damped Track and others.
- **Rigify** – Blender's bundled auto-rigging add-on that generates a full control rig from a meta-rig.
- **Bone collections** – Organising bones into named groups (replaced numbered bone layers in Blender 4.0).
- **Walk cycle** – A looping walk built from contact, down, passing and up poses.
- **Retargeting** – Moving animation from one skeleton to another, for example from motion capture.
- **A-pose / T-pose** – Standard neutral character poses for rigging.

## 9. Simulation and effects

- **Rigid body** – Solid objects that collide and fall (active and passive bodies).
- **Cloth, soft body** – Fabric and squashy objects.
- **Fluid (Mantaflow)** – Liquid, smoke and fire in a domain object; resolution sets detail and bake time.
- **Particle system** – Emitted particles or hair, rendered as points, objects or strands.
- **Bake (simulation cache)** – Precomputing a simulation so playback and rendering are consistent.
- **Grease Pencil** – 2D drawing and animation in 3D space (rebuilt as Grease Pencil v3 in Blender 4.3).

## 10. Rendering and output

- **Render engines** – EEVEE (real-time rasteriser; rebuilt as "EEVEE Next" in Blender 4.2), Cycles (path tracer, physically accurate, slower), Workbench (flat preview shading).
- **Samples / adaptive sampling / noise threshold** – How many light paths Cycles traces per pixel and when it can stop early.
- **Denoising** – OpenImageDenoise (CPU or GPU) or OptiX (NVIDIA) cleans up low-sample noise.
- **Light paths / bounces** – Limits on reflections and transmission; caustics are expensive.
- **Motion blur** – Blur from movement during the shutter interval.
- **Colour management** – View transform AgX (default since 4.0, replacing Filmic) or Standard; Look adjusts contrast.
- **Resolution and aspect ratio** – 1920×1080 (16:9), 1080×1920 (9:16 vertical), 1080×1080 (1:1).
- **Output format** – Render animation to an image sequence (PNG, or OpenEXR for compositing) and encode afterwards, so a crash does not lose the whole render; FFmpeg video (H.264 in MP4) for quick deliveries.
- **Compositor** – Node-based post-processing (glare, colour correction, lens distortion).
- **Render layers / view layers and passes** – Separate outputs (diffuse, shadow, mist, cryptomatte) for compositing.
- **Viewport render / playblast** – A quick preview render from the viewport to check timing.

## 11. Python scripting (bpy)

- **bpy** – Blender's Python API.
- **bpy.data vs bpy.context vs bpy.ops** – Direct access to file data (preferred in scripts) / the current state (active object, scene) / operators that mimic UI actions and depend on context.
- **keyframe_insert(data_path=..., frame=...)** – Inserts a key on a property from Python.
- **fcurves and keyframe_points** – Access to curves for setting interpolation, easing and modifiers.
- **Add-on** – A Python package that extends Blender; from Blender 4.2 most are distributed as **Extensions**.
- **Headless / background mode** – Running Blender without a UI (`blender -b file.blend -P script.py`) for batch renders.

## 12. Pipeline and file formats

- **.blend** – Blender's native file; can pack textures inside.
- **Link vs append** – Reference data from another .blend (stays updated) / copy it in.
- **glTF 2.0 (.glb)** – Web and game standard with PBR materials and animation.
- **FBX** – Common for game engines and animation exchange.
- **USD** – Scene description format for large pipelines.
- **OBJ / STL** – Simple static geometry; STL for 3D printing.
- **Gaussian splats** – A point-based scene representation from captured or generated imagery, importable in Blender 5.3+.
- **Asset Browser** – Blender's library for reusable objects, materials and poses.

---

## Sources

- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender Python API reference: https://docs.blender.org/api/current/
- Blender release notes (version-specific changes): https://developer.blender.org/docs/release_notes/
- MCP for Blender README: https://github.com/ahujasid/mcp-for-blender
- Thomas, F. and Johnston, O. (1981). *The Illusion of Life: Disney Animation*. Disney Editions.
- Poly Haven (CC0 HDRIs, textures and models): https://polyhaven.com

# Video Game Design & Development Glossary

A working dictionary for writing prompts about video games. Definitions are written in our own words, grounded in the sources listed at the end. Terms are grouped by subfield. Where a term is engine-specific, the engine is named.

**How to use it in prompts:** pick the subfield your task belongs to, borrow the precise terms (e.g. say "horizontal resequencing" rather than "music that changes"), and add the relevant engine section if the task is implementation work.

## Contents

1. [Core game design and theory](#1-core-game-design-and-theory)
2. [Mechanics, systems and balance](#2-mechanics-systems-and-balance)
3. [Combat and action design](#3-combat-and-action-design)
4. [Level and world design](#4-level-and-world-design)
5. [Narrative and writing](#5-narrative-and-writing)
6. [UX, UI and accessibility](#6-ux-ui-and-accessibility)
7. [Art, VFX and technical art](#7-art-vfx-and-technical-art)
8. [Animation](#8-animation)
9. [Audio](#9-audio)
10. [Programming, rendering and engine architecture](#10-programming-rendering-and-engine-architecture)
11. [Unity](#11-unity)
12. [Unreal Engine](#12-unreal-engine)
13. [Godot](#13-godot)
14. [AI (non-player characters)](#14-ai-non-player-characters)
15. [Multiplayer and networking](#15-multiplayer-and-networking)
16. [Monetization, live ops and analytics](#16-monetization-live-ops-and-analytics)
17. [Production, QA and release](#17-production-qa-and-release)
18. [Genres and formats](#18-genres-and-formats)
19. [Player culture and community slang](#19-player-culture-and-community-slang)

---

## 1. Core game design and theory

- **Aesthetics (MDA sense)** – The emotional responses a game aims to evoke in the player, such as challenge, fantasy, discovery or fellowship. The "A" in MDA.
- **Affordance** – A property of an object or interface that signals how it can be used, e.g. a ledge with a lighter trim that reads as climbable.
- **Agency** – The player's sense that their choices meaningfully change outcomes.
- **Bartle taxonomy** – A classification of multiplayer player motivations into Achievers, Explorers, Socializers and Killers.
- **Core fantasy** – The one-sentence role or experience the game promises ("be a lone samurai", "run a theme park").
- **Core loop** – The smallest repeated cycle of actions that makes up most play time, typically act, get reward, improve, act again.
- **Compulsion loop** – A core loop deliberately tuned around reward anticipation; often used critically for designs that exploit habit.
- **Design pillars** – Three to five guiding statements every feature is checked against.
- **Dynamics (MDA sense)** – The run-time behavior that emerges when mechanics meet player input, e.g. camping, rushing, bluffing.
- **Emergence / emergent gameplay** – Outcomes that arise from interacting systems rather than from scripted content.
- **Flow** – Csikszentmihalyi's state of full absorption, reached when challenge closely matches skill.
- **Game Design Document (GDD)** – The living reference describing a game's vision, systems, content and rules; often replaced by a wiki or one-page docs.
- **Game feel / juice** – The moment-to-moment tactile quality of control and feedback; "juice" is the extra feedback (screen shake, particles, squash, sound) layered on actions.
- **Hook** – The feature or idea that grabs attention and differentiates the game.
- **Intrinsic vs extrinsic motivation** – Playing for the activity's own sake vs. for external rewards (loot, ranks, currency).
- **Lusory attitude** – Suits' term for accepting a game's unnecessary obstacles in order to play.
- **Magic circle** – The conceptual boundary inside which game rules and meanings apply.
- **MDA framework** – Mechanics–Dynamics–Aesthetics (Hunicke, LeBlanc, Zubek): designers build up from mechanics, players experience down from aesthetics.
- **Meaningful choice** – A decision with understandable, consequential, non-obvious trade-offs.
- **Mechanics** – The rules and actions available to players and systems. The "M" in MDA.
- **Meta loop** – The longer cycle wrapped around the core loop: progression, collection, unlocks, season goals.
- **Player fantasy** – See core fantasy; often used per class or role ("the tank fantasy").
- **Player types (Hodent, Quantic Foundry)** – Motivation models beyond Bartle; Quantic Foundry measures action, social, mastery, achievement, immersion and creativity.
- **Playtest** – A session where real players use the game while designers observe; formal, informal, or "kleenex" (each tester used only once for fresh eyes).
- **Prototype** – A rough build made to answer one design question; types include paper, grey-box, vertical-slice and "find the fun" prototypes.
- **Ludonarrative dissonance** – Conflict between what the story says and what the gameplay rewards.
- **Ludology vs narratology** – The academic debate on whether games are best studied as systems of play or as stories.
- **Risk–reward** – Pairing a greater chance of failure with a greater payoff.
- **Second-order design** – Designing the rules that let players create their own experiences rather than designing the experiences directly.
- **Three Cs** – Character, Camera, Controls: the foundation of moment-to-moment feel.
- **Toy vs game** – A toy is open-ended play with a system; a game adds goals and constraints to a toy.
- **Vertical slice** – A small section of the game built to final quality, proving the full pipeline and target experience.

## 2. Mechanics, systems and balance

- **Action economy** – The budget of actions a player gets per turn or time unit.
- **Balance** – Tuning so that options are viable and no single choice dominates.
- **Buff / debuff** – A temporary positive or negative modification to stats or abilities.
- **Cooldown** – Time that must pass before an ability can be reused.
- **Counterplay** – The ways an opponent can respond to or neutralize a strategy.
- **Crafting** – Combining resources into items, often via recipes.
- **Damage over time (DoT) / heal over time (HoT)** – Effects that apply damage or healing in ticks.
- **Deterministic vs stochastic** – Systems whose outcomes are fully predictable vs. those involving randomness.
- **Difficulty curve** – How challenge changes over the course of play; often a sawtooth of rising tension and relief.
- **Dominant strategy** – An option strictly better than the alternatives, collapsing meaningful choice.
- **Dynamic difficulty adjustment (DDA)** – Automatically altering challenge based on player performance.
- **Economy (game economy)** – The flows of resources: faucets (sources), sinks (drains), converters and stores.
- **Faucet / sink** – A source that adds currency or items to the economy / a mechanism that removes them, to control inflation.
- **Hit points (HP)** – Numeric health; reaching zero means defeat.
- **Input randomness vs output randomness** – Randomness before a decision (map, draw) vs. after it (to-hit roll); input randomness usually feels fairer.
- **Intransitive mechanics** – Rock–paper–scissors relationships where no option beats all others.
- **Loot table / drop table** – Weighted list defining what rewards can drop and how often.
- **Meta (metagame)** – The prevailing set of strongest strategies in a community; also "the game around the game".
- **Mana / stamina / resource bar** – A depleting pool that gates actions.
- **Min-maxing** – Optimizing a build by maximizing strengths and dumping weaknesses.
- **Nerf / buff (balance sense)** – Weakening / strengthening an option in a patch.
- **Pity timer / pity system** – A guarantee that a rare reward drops after a set number of failed attempts.
- **Power curve** – How player strength grows relative to content over time.
- **Procedural generation (procgen)** – Creating content algorithmically from rules and seeds.
- **Progression system** – Structures that advance the player: XP and levels, skill trees, gear score, unlocks.
- **Pseudo-random distribution (PRD)** – Randomness adjusted to reduce streaks, so chances rise after failures.
- **RNG** – Random number generation; colloquially, luck in outcomes.
- **Rubber banding** – Helping trailing players or hindering leaders to keep a match close.
- **Sandbox** – A design emphasizing freedom and player-set goals.
- **Snowballing** – An early advantage compounding into an unstoppable lead.
- **Soft cap / hard cap** – A threshold past which a stat gains diminishing returns / an absolute maximum.
- **Spreadsheet design** – Modeling numbers (damage, costs, XP curves) in spreadsheets before implementing.
- **Stat / attribute** – A numeric property of a character or item, e.g. strength, armor, crit chance.
- **Systemic design** – Building interacting rule sets (fire spreads, water conducts) that combine predictably.
- **Time to kill (TTK) / time to win** – The average time to defeat an enemy or finish a match.
- **Tuning knobs** – Exposed parameters designers can adjust without code changes.
- **XP (experience points)** – Points that accumulate toward levels.

## 3. Combat and action design

- **Animation canceling** – Interrupting an animation's recovery with another action.
- **Aggro / threat** – The measure determining which player an enemy targets.
- **Aim assist** – Subtle help for controller aiming: friction (slowdown over targets), magnetism, bullet bending.
- **Attack phases: startup, active, recovery** – Wind-up frames before a hit can land, frames when it can hit, and frames before the attacker can act again.
- **Combo** – A sequence of actions chained together, often with a timing window.
- **Coyote time** – A short grace period letting a player still jump after leaving a ledge.
- **Crowd control (CC)** – Abilities that limit enemy action: stun, root, slow, knock-back, silence.
- **Frame data** – Exact frame counts of startup, active and recovery, plus advantage on hit or block.
- **Hitbox / hurtbox** – The volume that deals damage / the volume that can receive it.
- **Hitstop / hit pause** – Freezing for a few frames on impact to sell weight.
- **Hitscan vs projectile** – Weapons that hit instantly along a ray vs. ones that spawn travelling objects.
- **I-frames (invincibility frames)** – Frames during which a character cannot be damaged, e.g. during a dodge roll.
- **Input buffering** – Storing an input pressed slightly early and executing it when allowed.
- **Kiting** – Damaging an enemy while staying out of its reach.
- **Parry** – A timed defense that negates an attack and often opens a counter.
- **Poise / stagger / super armor** – Resistance to being interrupted by hits.
- **Recoil / spread / bloom** – Weapon kick, cone of inaccuracy, and inaccuracy that grows with sustained fire.
- **Telegraph** – A clear warning signal before an attack.
- **Tell** – A readable cue (animation, sound) that reveals intent; telegraphs are tells designed for fairness.
- **Tank / DPS / healer (holy trinity)** – Classic group roles: absorb damage, deal damage, restore health.

## 4. Level and world design

- **Blockout / grey-box / whitebox** – A level built from simple untextured shapes to test layout, scale and flow.
- **Breadcrumbing** – Small rewards or cues guiding players along a path.
- **Choke point** – A narrow area that funnels movement, important in shooters and strategy.
- **Critical path / golden path** – The shortest required route through a level or game.
- **Diegetic guidance** – Navigation cues that exist in the world, like lights, paint or architecture.
- **Encounter design** – Arranging enemies, terrain and resources into a deliberate combat or puzzle situation.
- **Gating** – Blocking areas until the player has an ability, key or progress flag (lock and key).
- **Gym / test level** – A level for testing metrics and mechanics in isolation.
- **Hub and spoke** – A central area connecting to multiple branching levels.
- **Landmark / weenie** – A large, visible feature for orientation; "weenie" is Disney's term for a visual magnet.
- **Leading lines** – Composition lines in the environment that draw the eye toward a goal.
- **Level metrics** – Standard dimensions derived from character abilities: jump height, door width, cover height.
- **Linear vs open world** – A fixed sequence of spaces vs. a continuous, freely traversable world.
- **Loop-back / shortcut** – A route that opens back to an earlier area, rewarding progress (common in Metroidvanias and soulslikes).
- **Negative space** – Empty areas that give rest, contrast or room for movement.
- **Pacing / intensity curve** – The planned rhythm of tension and rest across a level.
- **Points of interest (POI)** – Locations designed to attract exploration.
- **Prospect and refuge** – Spaces offering a view of the area (prospect) and a safe place to retreat (refuge).
- **Sightline** – A line of view between two points; key in shooter layouts.
- **Set dressing / set piece** – Props that make a space believable / a scripted, spectacular sequence.
- **Spawn point** – Where players or enemies appear.
- **Teaching level / onboarding level** – Spaces that introduce a mechanic safely, then test it, then twist it.
- **Verticality** – Use of height and multiple levels in a space.
- **Wayfinding** – How players orient themselves and decide where to go.
- **World building** – Developing a coherent setting: history, cultures, ecology, rules.

## 5. Narrative and writing

- **Barks** – Short, context-triggered lines from characters ("Reloading!").
- **Branching narrative** – A story with choice points leading to different paths; variants include branch-and-bottleneck and foldback.
- **Codex / lore entries** – Optional texts that expand the world.
- **Cutscene / cinematic** – A non-interactive scene; in-engine or pre-rendered.
- **Dialogue tree** – A structure of NPC lines and player responses.
- **Embedded vs emergent narrative** – Story written by designers vs. stories that arise from play.
- **Environmental storytelling** – Telling story through placement of objects and spaces.
- **Ink / Yarn Spinner / Twine** – Popular scripting tools for branching dialogue.
- **Interactive fiction (IF)** – Text-driven games where the player shapes a story.
- **Narrative designer** – The role that integrates story with gameplay, structure and systems (distinct from a pure writer).
- **Protagonist types** – Silent, voiced, player-defined (blank slate) or fixed characters.
- **Quest** – A task with objectives and rewards; types include main, side, fetch, escort and radiant (procedurally generated).
- **Quick-time event (QTE)** – A cinematic sequence requiring timed prompts.
- **Story beat** – The smallest meaningful unit of story change.
- **Storylets / quality-based narrative** – Content chunks unlocked by world-state conditions rather than a fixed tree.
- **Voice-over (VO) / localization (L10n)** – Recorded dialogue / adapting text, audio and culture for other markets; internationalization (i18n) prepares the code for it.

## 6. UX, UI and accessibility

- **Accessibility options** – Remappable controls, subtitles, colorblind modes, difficulty assists, hold-to-toggle, screen-reader support. Reference: Game Accessibility Guidelines, Xbox Accessibility Guidelines.
- **Cognitive load** – Mental effort a player must spend; good UX minimizes unnecessary load.
- **Diegetic, non-diegetic, spatial and meta UI** – Interface in the game world (a wrist display), overlaid on screen (a health bar), placed in 3D space but not part of the fiction (waypoint markers), or shown as screen effects (blood splatter).
- **Feedback** – Visual, audio or haptic response confirming an action.
- **First-time user experience (FTUE)** – The opening minutes that teach and hook new players.
- **Games user research (GUR)** – Studying player behavior via playtests, surveys, eye-tracking and telemetry.
- **HUD (heads-up display)** – The persistent on-screen overlay: health, ammo, minimap.
- **Haptics** – Tactile feedback via controller vibration or adaptive triggers.
- **Onboarding / tutorialization** – Teaching mechanics; ideally learn-by-doing rather than text walls.
- **Readability** – How quickly players can parse what's happening on screen.
- **Safe zone / title-safe area** – Screen margins kept clear so UI isn't cut off on TVs.
- **Signposting** – Clear signals for what to do or where to go.
- **UI flow / wireframe** – Map of screens and transitions / low-fidelity screen layout.

## 7. Art, VFX and technical art

- **Albedo / base color** – The surface color without lighting.
- **Art bible / style guide** – Reference document defining the visual style.
- **Baking** – Precomputing data (lighting, normals, ambient occlusion) into textures.
- **Billboard** – A flat sprite that always faces the camera.
- **Cel shading / toon shading** – Non-photorealistic rendering with flat color bands.
- **Concept art** – Exploratory art to define characters, environments and props.
- **Decal** – A texture projected onto surfaces (bullet holes, grime).
- **Draw call** – A command to the GPU to render a batch of geometry; fewer is usually cheaper.
- **High-poly / low-poly** – A detailed sculpt / a game-ready model with fewer polygons.
- **Kitbashing / modular kit** – Building assets from reusable parts.
- **LOD (level of detail)** – Swapping lower-detail versions of a model at distance.
- **Normal map** – A texture faking surface detail via per-pixel normals.
- **PBR (physically based rendering)** – Material workflow based on real light behavior: metallic/roughness or specular/glossiness.
- **Pixel art / sprite sheet** – Low-resolution art drawn pixel by pixel / an image holding many animation frames.
- **Poly count / tri count** – Number of polygons or triangles in a model.
- **Retopology** – Rebuilding a clean, efficient mesh over a high-poly sculpt.
- **Shader** – A GPU program defining how surfaces or effects are drawn; vertex, pixel/fragment and compute shaders.
- **Silhouette / shape language** – Recognizability from outline alone; circles read friendly, triangles dangerous, squares sturdy.
- **Technical artist** – The bridge role between art and engineering: shaders, tools, pipelines, performance.
- **Texel density** – Texture pixels per world unit; keep consistent across assets.
- **Texture atlas / trim sheet** – Many textures packed into one image / a sheet of tileable strips used across modular geometry.
- **UV mapping / unwrapping** – Flattening a 3D surface into 2D coordinates for texturing.
- **VFX (visual effects)** – Particles, flipbooks, mesh effects and shaders for fire, magic, impacts.
- **Value / hue / saturation** – Brightness, color family and intensity; value contrast drives readability.

## 8. Animation

- **Animation blending / blend space (blend tree)** – Interpolating between animations based on parameters like speed and direction.
- **Animation state machine** – A graph of animation states (idle, walk, jump) with transition rules.
- **Animation retargeting** – Transferring animation between different skeletons.
- **Additive animation** – A layer added on top of a base pose (breathing, recoil).
- **Inverse kinematics (IK) / forward kinematics (FK)** – Solving joint rotations from an end target (foot on a step) / posing joints from root outward.
- **Keyframe** – A pose at a point in time that the system interpolates between.
- **Montage (Unreal) / animation event** – A playable animation clip with sections and notifies / a callback fired at a frame.
- **Motion capture (mocap)** – Recording real performers' movement.
- **Motion matching** – Choosing the best-fitting frame from a large mocap database each frame for fluid locomotion.
- **Ragdoll** – Physics-driven limp body simulation.
- **Rigging / skinning** – Building the skeleton and controls / binding mesh vertices to bones with weights.
- **Root motion** – Driving character movement from the animation's root bone rather than code.
- **12 principles of animation** – Disney's fundamentals: squash and stretch, anticipation, follow-through, timing and more.

## 9. Audio

- **Adaptive / dynamic music** – Music that reacts to gameplay state.
- **Ambience / room tone** – Background environmental sound beds.
- **Attenuation** – Volume and filtering changes with distance from the source.
- **Audio middleware** – Tools like Wwise and FMOD that sit between the engine and sound content.
- **Bus / mixer** – A routing channel where groups of sounds are processed and balanced.
- **Diegetic vs non-diegetic sound** – Sound existing in the world (a radio) vs. outside it (score).
- **Ducking / side-chaining** – Lowering one group (music) automatically when another (dialogue) plays.
- **Foley** – Recorded everyday sounds performed to picture: footsteps, cloth, props.
- **Horizontal resequencing** – Adaptive music technique that switches between musical sections in time.
- **Occlusion / obstruction** – Muffling sound blocked by geometry fully / partially.
- **Randomization / round-robin** – Varying pitch, volume or sample choice to avoid repetition.
- **Reverb zone** – A region applying acoustic reflections of a space.
- **RTPC (real-time parameter control)** – Wwise term for a game value driving audio properties; FMOD calls these parameters.
- **Spatial audio / HRTF / ambisonics** – 3D positional sound; head-related transfer functions simulate ear cues; ambisonics encodes a full sound field.
- **Stinger** – A short musical phrase triggered by an event.
- **Soundbank** – A packaged set of audio assets loaded together.
- **Vertical layering (vertical remixing)** – Adaptive music technique adding or removing simultaneous stems to change intensity.

## 10. Programming, rendering and engine architecture

- **Asset pipeline** – The process that imports, converts and packages content for the engine.
- **Back-face culling / frustum culling / occlusion culling** – Skipping triangles facing away, objects outside the camera view, and objects hidden behind others.
- **Collision layers / masks** – Filters controlling which objects can collide or detect each other.
- **Component** – A modular piece of behavior or data attached to an object.
- **Delta time** – Time since the last frame, used to keep movement frame-rate independent.
- **Deferred vs forward rendering** – Lighting computed after writing geometry to buffers vs. per object as drawn.
- **Entity Component System (ECS)** – Architecture separating entities (IDs), components (data) and systems (logic) for cache-friendly performance.
- **Fixed timestep** – Running physics at a constant rate independent of rendering.
- **Frame budget** – Time per frame: about 16.67 ms at 60 fps, 33.3 ms at 30 fps.
- **Game loop** – The cycle of processing input, updating state and rendering each frame.
- **Garbage collection (GC) spike** – A frame hitch caused by memory cleanup.
- **Global illumination (GI)** – Simulating indirect light bouncing between surfaces.
- **Object pooling** – Reusing objects instead of creating and destroying them.
- **Physics engine / rigidbody** – Simulates motion and collisions / a body moved by physics.
- **Post-processing** – Full-screen effects after rendering: bloom, tone mapping, color grading, depth of field.
- **Profiling** – Measuring CPU, GPU and memory costs to find bottlenecks.
- **Ray tracing / path tracing** – Rendering by tracing light rays; path tracing simulates many bounces for ground-truth results.
- **Raycast** – Casting a line to detect what it hits.
- **Render pipeline** – The ordered stages that turn scene data into pixels.
- **Scene graph** – Hierarchical tree of objects and their transforms.
- **Serialization** – Converting state into a storable format (save games, assets).
- **Shader compilation stutter** – Hitches when shaders compile at runtime; addressed with PSO caching and precompilation.
- **Streaming** – Loading assets or world sections on demand.
- **Upscaling (DLSS, FSR, XeSS)** – Rendering at lower resolution and reconstructing a sharper image; frame generation inserts interpolated frames.
- **Z-buffer / depth buffer** – Per-pixel depth used to resolve visibility.

## 11. Unity

- **Addressables** – Unity's system for loading assets by address, locally or from remote content.
- **Asset Store** – Unity's marketplace for assets and tools.
- **Coroutine** – A method that can pause and resume across frames (`yield`).
- **DOTS** – Data-Oriented Technology Stack: Entities (ECS), the C# Job System and the Burst compiler.
- **GameObject / Component / Transform** – Unity's base object, attached behaviors, and position-rotation-scale.
- **Input System** – Unity's action-based input package replacing the legacy Input Manager.
- **MonoBehaviour** – Base class for scripts with lifecycle callbacks (`Awake`, `Start`, `Update`, `FixedUpdate`).
- **Prefab / prefab variant** – A reusable GameObject template / an override of a base prefab.
- **ScriptableObject** – A data container asset independent of scenes; useful for configs and data-driven design.
- **Shader Graph / VFX Graph** – Node-based shader and GPU particle authoring.
- **Timeline / Cinemachine** – Sequencing tool for cutscenes / procedural camera system.
- **UI Toolkit / uGUI** – Unity's newer retained-mode UI system / the older Canvas-based UI.
- **URP / HDRP** – Universal Render Pipeline (scalable, all platforms) / High Definition Render Pipeline (high-end visuals).

## 12. Unreal Engine

- **Actor / Pawn / Character** – Any placeable object / an actor a controller can possess / a pawn with movement and capsule collision.
- **Actor Component / Scene Component** – Attachable behavior / a component with a transform.
- **Blueprint** – Unreal's visual scripting system; Blueprint classes extend C++ classes.
- **Enhanced Input** – Unreal's input framework with Input Actions and Mapping Contexts.
- **GameMode / GameState / PlayerController / PlayerState** – Server-only rules / replicated match state / player input and logic / replicated per-player data.
- **Gameplay Ability System (GAS)** – Framework for abilities, attributes, gameplay effects and gameplay tags, built for networked games.
- **Gameplay Tags** – Hierarchical labels (e.g. `Status.Stunned`) used for state and queries.
- **Level Sequencer (Sequencer)** – Cinematic and animation timeline editor.
- **Lumen** – Unreal 5's dynamic global illumination and reflections system.
- **MetaHuman** – Epic's framework for creating realistic digital humans.
- **Mass Entity** – Unreal's data-oriented framework for large crowds and simulations.
- **Nanite** – Virtualized geometry that streams and renders very high-poly meshes efficiently.
- **Niagara** – Unreal's VFX and particle system.
- **PCG framework** – Procedural Content Generation graphs for populating worlds.
- **StateTree / Behavior Tree** – Unreal's hierarchical state machine and its behavior-tree AI system.
- **UMG / Common UI** – Unreal Motion Graphics for UI widgets / a layer for cross-platform input-aware menus.
- **UObject / UPROPERTY / UFUNCTION** – Base class and reflection macros that expose C++ to the editor, Blueprint and replication.
- **World Partition / One File Per Actor / Data Layers** – Automatic grid-based world streaming / per-actor files for team editing / toggleable world content layers.

## 13. Godot

- **Autoload (singleton)** – A script or scene loaded globally at start.
- **GDScript** – Godot's Python-like scripting language; C# and GDExtension (C++, Rust and others) are alternatives.
- **Node** – Godot's basic building block; each has a type (Node2D, Node3D, Control, etc.).
- **Resource** – A data container (textures, materials, custom data) saved to disk; similar in use to Unity's ScriptableObject.
- **Scene / instancing** – A saved tree of nodes / reusing a scene inside another; Godot's equivalent of prefabs.
- **SceneTree** – The running hierarchy that manages active nodes and the main loop.
- **Signal** – Godot's observer pattern: nodes emit signals and others connect to them.
- **`_process` / `_physics_process`** – Per-frame and fixed-step callbacks.
- **Groups** – Tags for collections of nodes that can be called together.
- **Control nodes / themes** – Godot's UI node family / reusable styling.

## 14. AI (non-player characters)

- **A\* (A-star)** – Classic pathfinding algorithm using a heuristic to find shortest paths.
- **Behavior tree** – Hierarchical tree of selectors, sequences, decorators and tasks driving NPC decisions.
- **Blackboard** – Shared memory an AI reads and writes.
- **Director AI** – A system that adjusts pacing by spawning or withholding threats (as in the "AI Director" concept).
- **Finite state machine (FSM)** – AI defined as states with transitions.
- **GOAP (Goal-Oriented Action Planning)** – AI that plans a sequence of actions to satisfy goals.
- **Navmesh** – A mesh describing walkable areas for pathfinding.
- **Perception system** – Simulated senses (sight cones, hearing) for NPCs.
- **Steering behaviors / flocking (boids)** – Movement rules like seek, flee, avoid; group motion from separation, alignment and cohesion.
- **Utility AI** – Scoring possible actions and choosing the highest-value one.

## 15. Multiplayer and networking

- **Authoritative server** – The server owns the true game state to prevent cheating.
- **Client-side prediction / reconciliation** – The client simulates its own input immediately, then corrects when the server responds.
- **Dedicated server / listen server / peer-to-peer** – A standalone host / a player hosting while playing / players connected directly.
- **Desync** – Clients diverging from each other's state.
- **Lag compensation** – Server rewinds state to judge hits as the shooter saw them.
- **Latency / ping / jitter / packet loss** – Round-trip delay, its measure, its variance, and lost data.
- **Lockstep / rollback netcode** – All clients advance only with all inputs / predict and re-simulate when late inputs arrive (common in fighting games, e.g. GGPO).
- **Matchmaking / MMR / Elo** – Pairing players / matchmaking rating / a skill rating system.
- **Netcode** – General term for a game's networking implementation.
- **Replication** – Syncing object state from server to clients.
- **Tick rate** – How many times per second the server updates.
- **Interpolation / extrapolation** – Smoothing remote entities between known states / predicting beyond them.
- **Cross-play / cross-progression** – Playing across platforms / sharing progress across them.

## 16. Monetization, live ops and analytics

- **A/B test** – Comparing two variants with randomized player groups.
- **ARPU / ARPDAU / ARPPU** – Average revenue per user / per daily active user / per paying user.
- **Battle pass / season pass** – Tiered reward track unlocked by play over a season, with free and premium tracks.
- **CPI / UA** – Cost per install / user acquisition (paid marketing to gain players).
- **Churn** – Players who stop playing.
- **Conversion rate** – Share of players who make a purchase.
- **DAU / MAU / stickiness** – Daily and monthly active users; DAU÷MAU measures how habitually players return.
- **D1 / D7 / D30 retention** – Share of new players who return 1, 7 or 30 days after install.
- **Energy / stamina system** – A regenerating resource that limits play sessions.
- **Free-to-play (F2P) / premium / buy-to-play / subscription** – Revenue models.
- **Gacha / loot box** – Randomized paid rewards; regulated or disclosed differently by country (drop rates are often required).
- **Hard currency / soft currency** – Premium currency bought with money / currency earned through play.
- **IAP (in-app purchase)** – Purchases inside a game.
- **IAA (in-app advertising)** – Ad revenue, e.g. rewarded video, interstitials, banners; eCPM is revenue per 1,000 impressions.
- **Live ops / games as a service (GaaS)** – Ongoing content, events and tuning after launch.
- **LTV (lifetime value)** – Expected revenue from a player over their lifetime.
- **Pay-to-win (P2W)** – Purchases that give competitive advantage; generally poorly received.
- **Session length / sessions per day** – Engagement measures.
- **Telemetry** – Gameplay data sent from clients for analysis.
- **Whale / dolphin / minnow** – Industry slang for high, medium and low spenders.

## 17. Production, QA and release

- **Agile / Scrum / Kanban** – Iterative production methods using sprints, backlogs and boards.
- **Alpha / beta / gold (release candidate)** – Feature complete / content complete with bug fixing / final approved build.
- **Build / CI (continuous integration)** – A compiled version of the game / automated building and testing on each change.
- **Certification (cert) / TRC / TCR / Lotcheck** – Platform holder compliance requirements (Sony TRC, Xbox XR, Nintendo Lotcheck) a game must pass before release.
- **Crunch** – Prolonged mandatory overtime; widely criticized.
- **Day-one patch** – An update available at launch.
- **Early access** – Selling an unfinished game while development continues.
- **Feature creep / scope** – Uncontrolled feature growth / the total planned work.
- **Greenlight / milestone** – Approval to proceed / a contractual deliverable checkpoint.
- **Jira / Perforce / Git LFS** – Common task tracking and version control tools for large binary assets.
- **Kill feature / cut** – Removing planned content to protect schedule or quality.
- **Postmortem** – A review after a project: what went right and wrong.
- **Pre-production / production / post-production** – Planning and prototyping / building content / shipping and support.
- **QA (quality assurance)** – Testing to find defects; includes regression, smoke, compatibility, compliance and localization testing.
- **Repro steps / bug severity** – Steps to reproduce a bug / how bad it is (crash, blocker, major, minor, cosmetic).
- **Soft launch** – Releasing in limited markets to test metrics before global launch.
- **Store page / wishlist / Steam Next Fest** – PC marketing surfaces; wishlists strongly predict launch sales on Steam.

## 18. Genres and formats

- **4X** – Explore, expand, exploit, exterminate strategy.
- **Action RPG (ARPG)** – RPG with real-time combat.
- **Auto-battler** – Players build a team that fights automatically.
- **Battle royale** – Last-player-standing match with a shrinking play area.
- **Cozy game** – Low-stress, comforting play: farming, decorating, crafting.
- **Extraction shooter** – Enter a map, gather loot, and must escape to keep it.
- **Hyper-casual / casual / mid-core / hardcore** – Audience and complexity bands, mainly in mobile.
- **Immersive sim** – Systemic, first-person games allowing many approaches to each problem.
- **Metroidvania** – Interconnected map with ability-gated progression.
- **MMO / MMORPG** – Massively multiplayer online (role-playing) game.
- **MOBA** – Multiplayer online battle arena; team-based lane strategy.
- **Roguelike / roguelite** – Procedural runs with permadeath / with persistent meta progression between runs.
- **Soulslike** – Demanding melee combat, stamina management, checkpoint bonfires and lost currency on death.
- **Survival / crafting** – Managing needs (hunger, shelter) while gathering and building.
- **Tower defense** – Placing defenses along routes to stop waves.
- **Visual novel** – Story-focused, mostly text and art, often with choices.
- **XR (VR / AR / MR)** – Extended reality; locomotion and comfort options (teleport, vignette) are key design concerns.

## 19. Player culture and community slang

- **AFK** – Away from keyboard.
- **Cheese** – An unintended but effective tactic to beat a challenge.
- **Grind** – Repetitive play to earn resources or progress.
- **GG / GLHF** – Good game / good luck, have fun.
- **Speedrun / any% / 100%** – Finishing as fast as possible / with any completion / with full completion.
- **Smurf** – An experienced player on a new low-ranked account.
- **Theorycrafting** – Mathematically analyzing a game's systems to find optimal play.
- **Tilt** – Frustration that degrades play.
- **Zerg / rush** – Overwhelming with numbers early.

---

## Sources

These references shaped the definitions above. Definitions are paraphrased, not copied.

**Design theory**
- Hunicke, LeBlanc & Zubek, "MDA: A Formal Approach to Game Design and Game Research" (2004).
- Jesse Schell, *The Art of Game Design: A Book of Lenses* (3rd ed.).
- Steve Swink, *Game Feel*.
- Katie Salen & Eric Zimmerman, *Rules of Play*.
- Celia Hodent, *The Gamer's Brain*.
- Ernest Adams, *Fundamentals of Game Design*.
- Unity glossary, core game loop: https://unity.com/glossary/core-game-loop
- Quantic Foundry gamer motivation model: https://quanticfoundry.com
- Game Accessibility Guidelines: https://gameaccessibilityguidelines.com

**Engines**
- Godot docs, key concepts overview: https://docs.godotengine.org/en/stable/getting_started/introduction/key_concepts_overview.html
- Godot docs, list of features: https://docs.godotengine.org/en/stable/about/list_of_features.html
- Unity Manual: https://docs.unity3d.com/Manual/index.html
- Unreal Engine documentation: https://dev.epicgames.com/documentation/en-us/unreal-engine
- UE5 Blueprint terms (community): https://grzott.github.io/how-to-make-a-game-ue56-bp/glossary/ue56-terms.html

**Audio**
- Adaptive music overview: https://en.wikipedia.org/wiki/Adaptive_music
- Epic, horizontal composition: https://dev.epicgames.com/documentation/fortnite/horizontal-composition
- Audiokinetic Wwise and FMOD Studio documentation.

**Monetization and analytics**
- PocketGamer.biz mobile games industry glossary: https://www.pocketgamer.biz/the-mobile-games-industry-glossary/
- devtodev game analytics metrics glossary: https://devtodev.com/resources/articles/game-analytics-metrics-glossary
- GameAnalytics, free-to-play KPIs: https://www.gameanalytics.com/blog/free-play-key-performance-indicators
- Microsoft PlayFab metrics and terminology: https://learn.microsoft.com/gaming/playfab/features/analytics/metrics/metrics-and-terminology
- Game Developer, F2P key performance indicators: https://gamedeveloper.com/business/free-to-play-and-its-key-performance-indicators

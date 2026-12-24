# Knowledge index

Use this file to find the right glossary section fast. Match the user's words (left column) to a file and section, then open only that section. Section links are relative to the repository root.

## 1. Quick routing by what the user says

| If the request mentions… | Primary source | Also check |
|---|---|---|
| a game, level, player, combat, "feel", balance, Unity, Unreal, Godot, multiplayer, monetization | [game-design.md](glossaries/game-design.md) | computer-engineering (networking, graphics, performance) |
| a website, page, app UI, UX, layout, accessibility, SEO, "slow site", React, CSS, forms | [web-design.md](glossaries/web-design.md) | computer-engineering (security, databases, cloud) |
| designing, redesigning, reviewing or polishing a UI: landing page, dashboard, component, design system, "looks generic", "make it pop", "too busy", fonts, spacing, colour, onboarding, empty states, iOS or Android screens | [integrations/impeccable.md](integrations/impeccable.md) (**always**) and [design-quality.md](guides/design-quality.md) | web-design §3 to §7; prompt-best-practices §5 (agents) |
| code, software, hardware, chips, FPGA, embedded, OS, networks, cloud, databases, security, AI/ML, GPUs | [computer-engineering.md](glossaries/computer-engineering.md) | web-design for front-end work |
| a building, bridge, beam, concrete, steel, road, pipe, stormwater, drainage, foundation, construction, contract | [civil-engineering.md](glossaries/civil-engineering.md) | geotechnical-and-geodesy for ground conditions |
| rocks, minerals, outcrops, faults, folds, maps, stratigraphy, groundwater, mining, ore, oil and gas | [geology.md](glossaries/geoscience/geology.md) | geophysics for subsurface imaging |
| seismic, gravity, magnetics, resistivity, IP, EM, GPR, MT, borehole logs, inversion, "what's underground" | [geophysics.md](glossaries/geoscience/geophysics.md) | geology for interpretation, geotechnical for engineering use |
| soil, boreholes, SPT, CPT, slope stability, landslides, permafrost, GPS/GNSS, survey control, datums, remote sensing, GIS | [geotechnical-and-geodesy.md](glossaries/geoscience/geotechnical-and-geodesy.md) | civil-engineering sections 9 to 12, 21 |
| Blender, 3D model, 3D scene, render, animation, animate, keyframes, rigging, low poly, turntable, product render, motion, loop | [integrations/blender-mcp.md](integrations/blender-mcp.md) (**always**) and [3d-animation-blender.md](glossaries/3d-animation-blender.md) | game-design §7, §8 for game assets; prompt-best-practices §5 (agents). Math, diagram or explainer animation goes to Manim instead (see [manim.md](integrations/manim.md) §1) |
| Manim, math animation, explainer video, animate an equation, graph or proof, visual proof, "3Blue1Brown style", algorithm visualisation, 2D motion graphics from shapes and text | [integrations/manim.md](integrations/manim.md) (**always**) and [manim-math-animation.md](glossaries/manim-math-animation.md) | the field being explained (e.g. computer-engineering for algorithms); prompt-best-practices §5 (agents) |
| a prompt for a coding agent; refactor, clean up, "AI slop", code review, architecture, tests, "prove it works", linter migration, Oxlint; web or app UI animation, transitions, gestures, polish, "make it feel better", worst-case data, layout shift, every screen size; "grill me", stress-test my plan | [integrations/agent-skills.md](integrations/agent-skills.md) (stage map) | computer-engineering §10; web-design §3 to §7, §12, §13 |
| writing, improving or testing a prompt; agents; RAG; evals; image or video generation | [prompt-engineering.md](glossaries/prompt-engineering.md) | [prompt-best-practices.md](guides/prompt-best-practices.md) |
| investing, stocks, ETFs, bonds, economics, interest rates, inflation, portfolio, backtest | [economics-and-investing.md](glossaries/economics-and-investing.md) | [investing-bot-design.md](guides/investing-bot-design.md) for strategies and testing |
| Wealthsimple, TFSA, a trading or portfolio bot, automated investing, broker API | [integrations/wealthsimple-tfsa.md](integrations/wealthsimple-tfsa.md) (**always**) and [investing-bot-design.md](guides/investing-bot-design.md) | economics-and-investing §4, §11; computer-engineering for the code. To refresh the research, run [this prompt](prompts/finance/research-investing-wealthsimple-tfsa.md); to build a holdings monitor, start from [this one](prompts/finance/portfolio-drift-monitor.md) |
| anything else | [prompt-best-practices.md](guides/prompt-best-practices.md) and your own knowledge | Flag that no glossary covers the field |

**Always read** [guides/prompt-best-practices.md](guides/prompt-best-practices.md) section 2 (the skeleton) and section 12 (pre-flight checklist).

**Where to check a definition:** [geoscience/sources.md](glossaries/geoscience/sources.md), and the Sources section at the end of each other glossary.

## 2. Overlaps between files

Some topics live in two places. Read both when the task sits on the boundary.

| Topic | Engineering view | Earth-science view |
|---|---|---|
| Soil classification and site investigation | civil-engineering §9, §10 | geotechnical-and-geodesy: Soil description, Site investigation |
| Foundations, slopes, retaining walls | civil-engineering §11, §12 | geotechnical-and-geodesy: Slopes, foundations & geohazards |
| Seismic hazard and earthquake design | civil-engineering §7 | geophysics: Earthquake seismology, Surface waves (MASW, HVSR, Vs30) |
| Surveying, coordinates, datums | civil-engineering §21 | geotechnical-and-geodesy: Geodesy & datums, GNSS surveying |
| Groundwater | civil-engineering §13, §15 | geology: Hydrogeology |
| Canadian codes and regulations | civil-engineering §24 | geology: Economic geology (NI 43-101), geoscience README |
| Game networking, rendering, performance | game-design §10, §15 | computer-engineering §8, §17 |
| Web security, back end, cloud | web-design §15, §16 | computer-engineering §9, §13, §14 |
| LLMs, agents, AI products | prompt-engineering §1 to §8 | computer-engineering §15, §16 |

## 3. Section maps

### Game design: [glossaries/game-design.md](glossaries/game-design.md)

| Section | Use for |
|---|---|
| [1. Core game design and theory](glossaries/game-design.md#1-core-game-design-and-theory) | Core loop, MDA, player motivation, pillars, fun, design docs |
| [2. Mechanics, systems and balance](glossaries/game-design.md#2-mechanics-systems-and-balance) | Economies, progression, difficulty curves, balancing, RNG |
| [3. Combat and action design](glossaries/game-design.md#3-combat-and-action-design) | Game feel, hit-stop, i-frames, telegraphing, input buffering, coyote time |
| [4. Level and world design](glossaries/game-design.md#4-level-and-world-design) | Blockouts, pacing, sightlines, gating, open worlds |
| [5. Narrative and writing](glossaries/game-design.md#5-narrative-and-writing) | Story structure, branching dialogue, environmental storytelling |
| [6. UX, UI and accessibility](glossaries/game-design.md#6-ux-ui-and-accessibility) | HUD, menus, onboarding, accessibility options |
| [7. Art, VFX and technical art](glossaries/game-design.md#7-art-vfx-and-technical-art) | Art style, shaders, particles, LODs, texturing |
| [8. Animation](glossaries/game-design.md#8-animation) | Rigging, blend trees, root motion, IK |
| [9. Audio](glossaries/game-design.md#9-audio) | Adaptive music, sound design, middleware |
| [10. Programming, rendering and engine architecture](glossaries/game-design.md#10-programming-rendering-and-engine-architecture) | Game loop, ECS, physics, rendering pipeline, optimisation |
| [11. Unity](glossaries/game-design.md#11-unity) · [12. Unreal Engine](glossaries/game-design.md#12-unreal-engine) · [13. Godot](glossaries/game-design.md#13-godot) | Engine-specific implementation |
| [14. AI (non-player characters)](glossaries/game-design.md#14-ai-non-player-characters) | Behaviour trees, state machines, utility AI, navmesh |
| [15. Multiplayer and networking](glossaries/game-design.md#15-multiplayer-and-networking) | Netcode, rollback, client prediction, matchmaking |
| [16. Monetization, live ops and analytics](glossaries/game-design.md#16-monetization-live-ops-and-analytics) | F2P, retention, KPIs, battle passes |
| [17. Production, QA and release](glossaries/game-design.md#17-production-qa-and-release) | Milestones, vertical slice, certification, bug triage |
| [18. Genres and formats](glossaries/game-design.md#18-genres-and-formats) · [19. Player culture and community slang](glossaries/game-design.md#19-player-culture-and-community-slang) | Genre conventions, player vocabulary |

### Web design and development: [glossaries/web-design.md](glossaries/web-design.md)

| Section | Use for |
|---|---|
| [1. UX research and design process](glossaries/web-design.md#1-ux-research-and-design-process) | Personas, user testing, journeys, heuristics |
| [2. Information architecture and navigation](glossaries/web-design.md#2-information-architecture-and-navigation) | Sitemaps, menus, card sorting |
| [3. Interaction design and UI patterns](glossaries/web-design.md#3-interaction-design-and-ui-patterns) | Components, states, modals, feedback |
| [4. Visual design, layout, and design systems](glossaries/web-design.md#4-visual-design-layout-and-design-systems) · [5. Color](glossaries/web-design.md#5-color) · [6. Typography](glossaries/web-design.md#6-typography) | Grids, tokens, design systems, colour, type |
| [7. Accessibility](glossaries/web-design.md#7-accessibility) | WCAG 2.2, ARIA, contrast, keyboard access |
| [8. HTML and semantics](glossaries/web-design.md#8-html-and-semantics) · [9. CSS](glossaries/web-design.md#9-css) · [10. JavaScript and browser APIs](glossaries/web-design.md#10-javascript-and-browser-apis) | Front-end code |
| [11. Frameworks, rendering, and architecture](glossaries/web-design.md#11-frameworks-rendering-and-architecture) | React, SSR/SSG/CSR, hydration, routing |
| [12. Tooling, build, and testing](glossaries/web-design.md#12-tooling-build-and-testing) | Bundlers, linting, unit and end-to-end tests |
| [13. Performance](glossaries/web-design.md#13-performance) | Core Web Vitals (LCP, INP, CLS), Lighthouse, caching |
| [14. SEO and discoverability](glossaries/web-design.md#14-seo-and-discoverability) | Metadata, structured data, indexing |
| [15. Hosting, networking, and deployment](glossaries/web-design.md#15-hosting-networking-and-deployment) · [16. Security and privacy](glossaries/web-design.md#16-security-and-privacy) | CDN, DNS, HTTPS, CSP, OWASP, cookies |
| [17. Content, forms, and internationalization](glossaries/web-design.md#17-content-forms-and-internationalization) | Forms, validation, i18n |
| [18. Using these terms in prompts](glossaries/web-design.md#18-using-these-terms-in-prompts) | Ready-made tips for web prompts |

### Frontend design quality and Impeccable: [guides/design-quality.md](guides/design-quality.md)

Any request to design, build, redesign, review or improve a user interface must also follow [integrations/impeccable.md](integrations/impeccable.md): the prompt names Impeccable commands when the receiving agent can run them, and pastes the design-quality checks when it cannot.

| Section | Use for |
|---|---|
| [1. Write a design brief](guides/design-quality.md#1-write-a-design-brief-not-an-adjective) · [2. Match ambition to the surface](guides/design-quality.md#2-match-ambition-to-the-surface) | Audience, primary action, Persuade / Operate / Read / Experience modes, refinement vs redesign |
| [3. Generic-AI tells](guides/design-quality.md#3-generic-ai-tells-to-rule-out) · [4. Craft floor](guides/design-quality.md#4-the-craft-floor-checks-before-calling-it-done) | Defaults to forbid, contrast, spacing, type, states, copy checks |
| [5. How to review a design](guides/design-quality.md#5-how-to-review-a-design) · [6. Lines to paste](guides/design-quality.md#6-lines-to-paste-into-prompts) | Nielsen heuristic scores, cognitive load, P0 to P3 severity, ready-made prompt lines |
| [Impeccable §3. Commands](integrations/impeccable.md#3-the-command-vocabulary) · [§4. Writing the prompt](integrations/impeccable.md#4-how-to-write-a-prompt-that-uses-it) | Which command fits the user's words (`critique`, `bolder`, `polish`…), command chains, verification |

### Computer engineering and software: [glossaries/computer-engineering.md](glossaries/computer-engineering.md)

| Section | Use for |
|---|---|
| [Using this glossary in prompts](glossaries/computer-engineering.md#using-this-glossary-in-prompts) | Ready-made tips: name the layer, standard, units, constraints |
| [1. Digital logic](glossaries/computer-engineering.md#1-digital-logic-and-circuit-design) · [2. VLSI and EDA](glossaries/computer-engineering.md#2-vlsi-semiconductors-and-eda) | RTL, FPGAs, timing, metastability, synthesis |
| [3. Computer architecture](glossaries/computer-engineering.md#3-computer-architecture-and-microarchitecture) · [4. Memory and storage](glossaries/computer-engineering.md#4-memory-and-storage) · [5. Buses and I/O](glossaries/computer-engineering.md#5-buses-interconnects-and-io) | Pipelines, caches, ISA, DRAM, SSDs, PCIe, USB |
| [6. Embedded and real-time](glossaries/computer-engineering.md#6-embedded-and-real-time-systems) · [7. Operating systems](glossaries/computer-engineering.md#7-operating-systems) | Microcontrollers, RTOS, interrupts, scheduling |
| [8. Networking](glossaries/computer-engineering.md#8-networking) · [9. Distributed systems and cloud](glossaries/computer-engineering.md#9-distributed-systems-and-cloud) | TCP/IP, consensus, Kubernetes, SLOs |
| [10. Software engineering](glossaries/computer-engineering.md#10-software-engineering-and-process) · [11. Languages and compilers](glossaries/computer-engineering.md#11-programming-languages-and-compilers) · [12. Algorithms](glossaries/computer-engineering.md#12-data-structures-algorithms-and-complexity) | Testing, CI/CD, ADRs, types, Big-O |
| [13. Databases](glossaries/computer-engineering.md#13-databases-and-data-engineering) · [14. Security](glossaries/computer-engineering.md#14-security-and-cryptography) | SQL, indexing, ETL, threat models, crypto |
| [15. Machine learning](glossaries/computer-engineering.md#15-machine-learning-and-deep-learning) · [16. LLMs and generative AI](glossaries/computer-engineering.md#16-large-language-models-and-generative-ai) | Training, evaluation, transformers, fine-tuning |
| [17. Parallel computing, GPUs and HPC](glossaries/computer-engineering.md#17-parallel-computing-gpus-and-hpc) · [18. Quantum computing](glossaries/computer-engineering.md#18-quantum-computing) | CUDA, MPI, qubits |
| [19. Units and notation](glossaries/computer-engineering.md#19-units-prefixes-and-notation) · [20. Commonly confused terms](glossaries/computer-engineering.md#20-commonly-confused-terms) | GB vs GiB, latency vs throughput, and similar traps |

### Civil engineering: [glossaries/civil-engineering.md](glossaries/civil-engineering.md)

| Section | Use for |
|---|---|
| [1. General practice and design philosophy](glossaries/civil-engineering.md#1-general-practice-and-design-philosophy) | Limit states design, load factors, serviceability |
| [2. Structural analysis](glossaries/civil-engineering.md#2-structural-analysis-and-mechanics) · [3. Concrete](glossaries/civil-engineering.md#3-reinforced-and-prestressed-concrete) · [4. Steel](glossaries/civil-engineering.md#4-structural-steel) · [5. Timber and masonry](glossaries/civil-engineering.md#5-timber-and-masonry) | Beams, columns, connections, member design |
| [6. Bridges](glossaries/civil-engineering.md#6-bridges) · [7. Earthquake engineering](glossaries/civil-engineering.md#7-earthquake-engineering) · [8. Wind, snow and other loads](glossaries/civil-engineering.md#8-wind-snow-and-other-loads) | Bridge types, seismic design, environmental loads |
| [9. Soil properties](glossaries/civil-engineering.md#9-geotechnical-soil-properties-and-classification) · [10. Site investigation](glossaries/civil-engineering.md#10-geotechnical-site-investigation-and-testing) · [11. Foundations](glossaries/civil-engineering.md#11-geotechnical-foundations) · [12. Slopes and retaining](glossaries/civil-engineering.md#12-geotechnical-slopes-retaining-structures-and-ground-improvement) | Geotechnical engineering |
| [13. Hydrology](glossaries/civil-engineering.md#13-hydrology) · [14. Hydraulics](glossaries/civil-engineering.md#14-hydraulics-and-open-channel-flow) · [15. Stormwater, water and wastewater](glossaries/civil-engineering.md#15-stormwater-water-supply-and-wastewater) · [16. Dams, coastal and river](glossaries/civil-engineering.md#16-dams-coastal-and-river-engineering) | Water resources: rational method, IDF curves, detention, culverts |
| [17. Geometric design](glossaries/civil-engineering.md#17-transportation-geometric-design) · [18. Traffic](glossaries/civil-engineering.md#18-transportation-traffic-engineering) · [19. Pavements](glossaries/civil-engineering.md#19-pavements-and-road-materials) | Roads and transportation |
| [20. Materials testing](glossaries/civil-engineering.md#20-construction-materials-and-testing) · [21. Surveying](glossaries/civil-engineering.md#21-surveying-and-geomatics) · [22. Construction methods](glossaries/civil-engineering.md#22-construction-methods-and-site-works) | Site and materials work |
| [23. Project delivery and contracts](glossaries/civil-engineering.md#23-project-delivery-contracts-and-management) · [24. Canadian codes](glossaries/civil-engineering.md#24-canadian-codes-standards-and-regulatory-terms) · [25. Abbreviations](glossaries/civil-engineering.md#25-abbreviations) | Contracts, NBCC, CSA standards, acronyms |

### Geology: [glossaries/geoscience/geology.md](glossaries/geoscience/geology.md)

| Section | Use for |
|---|---|
| [Earth structure & plate tectonics](glossaries/geoscience/geology.md#earth-structure--plate-tectonics) · [Mineralogy](glossaries/geoscience/geology.md#mineralogy) | Big-picture geology, mineral ID |
| [Igneous](glossaries/geoscience/geology.md#igneous-petrology--volcanology) · [Sedimentology](glossaries/geoscience/geology.md#sedimentology--sedimentary-petrology) · [Metamorphic](glossaries/geoscience/geology.md#metamorphic-petrology) | Rock types and petrology |
| [Stratigraphy & geochronology](glossaries/geoscience/geology.md#stratigraphy--geochronology) · [Structural geology](glossaries/geoscience/geology.md#structural-geology) | Layers, dating, faults, folds, strike and dip |
| [Glacial & Quaternary](glossaries/geoscience/geology.md#geomorphology-glacial--quaternary-geology) · [Hydrogeology](glossaries/geoscience/geology.md#hydrogeology) · [Geochemistry](glossaries/geoscience/geology.md#geochemistry) | Surficial geology, aquifers, sampling and assays |
| [Economic geology & mineral exploration](glossaries/geoscience/geology.md#economic-geology--mineral-exploration) · [Petroleum geology](glossaries/geoscience/geology.md#petroleum-geology) | Deposits, NI 43-101, resources, reservoirs |
| [Field methods & mapping](glossaries/geoscience/geology.md#field-methods--mapping) · [Canadian geology](glossaries/geoscience/geology.md#canadian-geology) | Field work, Canadian provinces and terranes |

### Geophysics: [glossaries/geoscience/geophysics.md](glossaries/geoscience/geophysics.md)

| Section | Use for |
|---|---|
| [General concepts & signal processing](glossaries/geoscience/geophysics.md#general-concepts--signal-processing) · [Survey design & QA/QC](glossaries/geoscience/geophysics.md#survey-design--qaqc) | Any survey plan or data processing task |
| [Seismic refraction](glossaries/geoscience/geophysics.md#seismic-refraction) · [Seismic reflection](glossaries/geoscience/geophysics.md#seismic-reflection) · [Surface waves & passive seismic](glossaries/geoscience/geophysics.md#surface-waves--passive-seismic) · [Earthquake seismology](glossaries/geoscience/geophysics.md#earthquake-seismology) | Depth to bedrock, Vs30, MASW, HVSR, earthquakes |
| [Gravity](glossaries/geoscience/geophysics.md#gravity) · [Magnetics](glossaries/geoscience/geophysics.md#magnetics) | Potential-field surveys, anomalies, corrections |
| [DC resistivity](glossaries/geoscience/geophysics.md#dc-resistivity) · [Induced polarization](glossaries/geoscience/geophysics.md#induced-polarization-ip) · [EM methods](glossaries/geoscience/geophysics.md#electromagnetic-em-methods) · [Magnetotellurics](glossaries/geoscience/geophysics.md#magnetotellurics-mt) | Electrical and electromagnetic methods |
| [GPR](glossaries/geoscience/geophysics.md#ground-penetrating-radar-gpr) · [Radiometrics](glossaries/geoscience/geophysics.md#radiometrics-gamma-ray-spectrometry) · [Borehole geophysics](glossaries/geoscience/geophysics.md#borehole-geophysics--well-logging) | Shallow imaging, gamma-ray, well logs |
| [Modelling & inversion](glossaries/geoscience/geophysics.md#modelling--inversion) · [Physical properties of rocks](glossaries/geoscience/geophysics.md#physical-properties-of-rocks) | Inversion, non-uniqueness, property contrasts |

### Geotechnical, geodesy and GNSS: [glossaries/geoscience/geotechnical-and-geodesy.md](glossaries/geoscience/geotechnical-and-geodesy.md)

| Section | Use for |
|---|---|
| [Soil description & classification](glossaries/geoscience/geotechnical-and-geodesy.md#soil-description--classification) · [Soil mechanics](glossaries/geoscience/geotechnical-and-geodesy.md#soil-mechanics) | USCS, Atterberg limits, effective stress, consolidation |
| [Site investigation & in-situ testing](glossaries/geoscience/geotechnical-and-geodesy.md#site-investigation--in-situ-testing) | Boreholes, SPT, CPT, sampling |
| [Rock mechanics & rock mass classification](glossaries/geoscience/geotechnical-and-geodesy.md#rock-mechanics--rock-mass-classification) | RQD, RMR, Q-system, GSI |
| [Slopes, foundations & geohazards](glossaries/geoscience/geotechnical-and-geodesy.md#slopes-foundations--geohazards) · [Permafrost & cold regions](glossaries/geoscience/geotechnical-and-geodesy.md#permafrost--cold-regions) | Landslides, factor of safety, frost, thaw settlement |
| [Geodesy & datums](glossaries/geoscience/geotechnical-and-geodesy.md#geodesy--datums) · [GNSS surveying](glossaries/geoscience/geotechnical-and-geodesy.md#gnss-surveying) · [Remote sensing & GIS](glossaries/geoscience/geotechnical-and-geodesy.md#remote-sensing--gis) | NAD83(CSRS), CGVD2013, RTK, PPP, LiDAR, InSAR |

### 3D modelling, animation and Blender: [glossaries/3d-animation-blender.md](glossaries/3d-animation-blender.md)

Any request to create or change something in Blender, or a 3D scene or animation, must also follow [integrations/blender-mcp.md](integrations/blender-mcp.md): the prompt runs through MCP for Blender.

| Section | Use for |
|---|---|
| [1. Scene, units and organisation](glossaries/3d-animation-blender.md#1-scene-units-and-organisation) · [2. Modelling and topology](glossaries/3d-animation-blender.md#2-modelling-and-topology) · [3. Modifiers and Geometry Nodes](glossaries/3d-animation-blender.md#3-modifiers-and-geometry-nodes) | Scale, collections, quads, low poly, hard surface, procedural modelling |
| [4. UVs, materials and shading](glossaries/3d-animation-blender.md#4-uvs-materials-and-shading) · [5. Lighting and world](glossaries/3d-animation-blender.md#5-lighting-and-world) · [6. Cameras and composition](glossaries/3d-animation-blender.md#6-cameras-and-composition) | Principled BSDF, PBR, HDRIs, three-point lighting, focal length, turntables |
| [7. Animation fundamentals](glossaries/3d-animation-blender.md#7-animation-fundamentals) · [8. Rigging and character animation](glossaries/3d-animation-blender.md#8-rigging-and-character-animation) · [9. Simulation and effects](glossaries/3d-animation-blender.md#9-simulation-and-effects) | Keyframes, Graph Editor, loops, NLA, armatures, IK, Rigify, physics |
| [10. Rendering and output](glossaries/3d-animation-blender.md#10-rendering-and-output) · [11. Python scripting (bpy)](glossaries/3d-animation-blender.md#11-python-scripting-bpy) · [12. Pipeline and file formats](glossaries/3d-animation-blender.md#12-pipeline-and-file-formats) | EEVEE vs Cycles, AgX, image sequences, bpy, glTF, FBX |

### Manim and math animation: [glossaries/manim-math-animation.md](glossaries/manim-math-animation.md)

Any request for a math, science or technical explainer animation must also follow [integrations/manim.md](integrations/manim.md): the prompt is written for ManimGL (3Blue1Brown's Manim), and the receiving AI can load the [ManimGL skill](skills/manimgl/SKILL.md).

| Section | Use for |
|---|---|
| [1. Libraries and setup](glossaries/manim-math-animation.md#1-libraries-and-setup) · [2. Scenes, rendering and interactive development](glossaries/manim-math-animation.md#2-scenes-rendering-and-interactive-development) | ManimGL vs Community Edition, install, config, quality flags, `self.embed()` |
| [3. Mobjects and layout](glossaries/manim-math-animation.md#3-mobjects-and-layout) · [4. Tex, text and numbers](glossaries/manim-math-animation.md#4-tex-text-and-numbers) | Shapes, groups, placement, colours, Tex, t2c, substring indexing, live numbers |
| [5. Animations and timing](glossaries/manim-math-animation.md#5-animations-and-timing) · [6. Graphs, plots and coordinate systems](glossaries/manim-math-animation.md#6-graphs-plots-and-coordinate-systems) | Transforms, TransformMatchingStrings, easing, ValueTracker, updaters, Axes, plots, Riemann sums, plane transformations |
| [7. Camera and 3D](glossaries/manim-math-animation.md#7-camera-and-3d) · [8. Explainer craft and pedagogy](glossaries/manim-math-animation.md#8-explainer-craft-and-pedagogy) | self.frame zooms, reorient, 3D surfaces, storyboards, colour coding, pacing |

### Economics and investing: [glossaries/economics-and-investing.md](glossaries/economics-and-investing.md)

| Section | Use for |
|---|---|
| [1. Macroeconomics](glossaries/economics-and-investing.md#1-macroeconomics) · [2. Central banks, rates and currency](glossaries/economics-and-investing.md#2-central-banks-rates-and-currency) · [3. Indicators](glossaries/economics-and-investing.md#3-indicators-source-schedule-and-predictive-value) | GDP, CPI, policy rates, yield curve, 2027 release dates, what predicts returns |
| [4. Market structure and orders](glossaries/economics-and-investing.md#4-market-structure-and-orders) · [5. Investments](glossaries/economics-and-investing.md#5-investments) · [6. Company analysis and valuation](glossaries/economics-and-investing.md#6-company-analysis-and-valuation) | Order types, spreads, ETFs, bonds, GICs, ratios, filings |
| [7. Portfolio construction](glossaries/economics-and-investing.md#7-portfolio-construction) · [8. Return and risk measures](glossaries/economics-and-investing.md#8-return-and-risk-measures) · [9. Evidence on common strategies](glossaries/economics-and-investing.md#9-evidence-on-common-strategies) | Allocation, rebalancing, CAGR, drawdown, Sharpe, index versus active |
| [10. Investor behaviour](glossaries/economics-and-investing.md#10-investor-behaviour) · [11. Backtesting and investing bots](glossaries/economics-and-investing.md#11-backtesting-and-investing-bots) · [12. Terms beginners often misuse](glossaries/economics-and-investing.md#12-terms-beginners-often-misuse) | Biases, look-ahead and survivorship bias, data feeds, guardrails |

### Prompt engineering: [glossaries/prompt-engineering.md](glossaries/prompt-engineering.md)

| Section | Use for |
|---|---|
| [1. Prompt anatomy](glossaries/prompt-engineering.md#1-prompt-anatomy) · [2. Example-based prompting](glossaries/prompt-engineering.md#2-example-based-prompting-in-context-learning) · [3. Reasoning techniques](glossaries/prompt-engineering.md#3-reasoning-techniques) | Building blocks of every prompt |
| [4. Workflow and structure](glossaries/prompt-engineering.md#4-workflow-and-structure) · [5. Context and retrieval](glossaries/prompt-engineering.md#5-context-and-retrieval) · [6. Agents and tools](glossaries/prompt-engineering.md#6-agents-and-tools) | Chains, RAG, agent prompts |
| [7. Output control and decoding](glossaries/prompt-engineering.md#7-output-control-and-decoding) · [8. Quality, testing and safety](glossaries/prompt-engineering.md#8-quality-testing-and-safety) | Structured outputs, evals, prompt injection |
| [9. Image generation](glossaries/prompt-engineering.md#9-image-generation) · [10. Video generation](glossaries/prompt-engineering.md#10-video-generation) | Image and video model prompts |

### Agent skills by stage: [integrations/agent-skills.md](integrations/agent-skills.md)

The installed skills live in [`.claude/skills/`](.claude/skills/). Open a skill's own `SKILL.md` only when you need its exact values.

| Section | Use for |
|---|---|
| [1. The stage map](integrations/agent-skills.md#1-the-stage-map) | Which skill belongs to which of the seven stages |
| [2. How the machine uses skills itself](integrations/agent-skills.md#2-how-the-machine-uses-skills-itself) | Grilling mode (Stage 2), borrowed vocabulary (Stage 4), the prompt-slop and prompt-judo pass (Stage 7) |
| [3. Engineering skills](integrations/agent-skills.md#3-the-engineering-skills) | `grill-me`, `improve-codebase-architecture`, `create-verification-skill`, `thermo-nuclear-code-quality-review`, `deslop`, `migrate-oxlint-config` and their helpers |
| [4. UI craft skills](integrations/agent-skills.md#4-the-ui-craft-skills) | Emil Kowalski's motion skills and Jakub Krehel's interface skills, with trigger words |
| [5. Writing a prompt that uses skills](integrations/agent-skills.md#5-writing-a-prompt-that-uses-skills) · [6. Installing](integrations/agent-skills.md#6-installing) | Lines to paste, common chains, install commands for "Tips for running it" |

## 4. Worked examples

| Example | Shows |
|---|---|
| [examples/geophysics-landfill-survey.md](examples/geophysics-landfill-survey.md) | Lay request turned into a multi-method near-surface survey design prompt |
| [examples/web-landing-page-impeccable.md](examples/web-landing-page-impeccable.md) | "My site looks like every AI site" turned into an Impeccable agent prompt with a design brief and scored before-and-after critique |
| [examples/civil-stormwater-detention.md](examples/civil-stormwater-detention.md) | High-risk engineering prompt with variables for jurisdiction-specific criteria |
| [examples/game-design-combat-feel.md](examples/game-design-combat-feel.md) | Vague "make it feel better" turned into a game-feel audit with engine specifics |
| [examples/web-performance-audit.md](examples/web-performance-audit.md) | "My site is slow" turned into a Core Web Vitals audit agent prompt |
| [examples/computer-engineering-fpga-button.md](examples/computer-engineering-fpga-button.md) | Beginner FPGA request turned into a SystemVerilog design-and-verify prompt |
| [examples/blender-campfire-loop.md](examples/blender-campfire-loop.md) | "Make a looping animation in Blender" turned into an MCP for Blender agent prompt |
| [examples/manim-pythagoras-explainer.md](examples/manim-pythagoras-explainer.md) | "Make a 3Blue1Brown-style video" turned into a ManimGL agent prompt with storyboard and render checks |
| [examples/coding-agent-skill-chain.md](examples/coding-agent-skill-chain.md) | "An AI wrote messy code and a janky dropdown" turned into a Claude Code prompt that chains verification, strict review, de-slop and motion skills |

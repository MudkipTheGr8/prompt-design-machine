# Web Design and Development Glossary

A working vocabulary for writing prompts about websites: UX and UI design, visual design, typography, accessibility, HTML/CSS/JavaScript, frameworks, performance, SEO, hosting, and security. Definitions are written in plain words for prompt writers, not copied from the sources listed at the end.

Last checked against sources: December 2026. Web standards move fast, so terms marked *(evolving)* are worth re-checking before a prompt depends on their exact details.

## Contents

1. [UX research and design process](#1-ux-research-and-design-process)
2. [Information architecture and navigation](#2-information-architecture-and-navigation)
3. [Interaction design and UI patterns](#3-interaction-design-and-ui-patterns)
4. [Visual design, layout, and design systems](#4-visual-design-layout-and-design-systems)
5. [Color](#5-color)
6. [Typography](#6-typography)
7. [Accessibility](#7-accessibility)
8. [HTML and semantics](#8-html-and-semantics)
9. [CSS](#9-css)
10. [JavaScript and browser APIs](#10-javascript-and-browser-apis)
11. [Frameworks, rendering, and architecture](#11-frameworks-rendering-and-architecture)
12. [Tooling, build, and testing](#12-tooling-build-and-testing)
13. [Performance](#13-performance)
14. [SEO and discoverability](#14-seo-and-discoverability)
15. [Hosting, networking, and deployment](#15-hosting-networking-and-deployment)
16. [Security and privacy](#16-security-and-privacy)
17. [Content, forms, and internationalization](#17-content-forms-and-internationalization)
18. [Using these terms in prompts](#18-using-these-terms-in-prompts)
19. [Sources](#sources)

---

## 1. UX research and design process

- **User experience (UX)**: Everything a person perceives and feels while using a product, from finding it to finishing a task with it.
- **User interface (UI)**: The visible, operable surface of a product: screens, controls, text, and feedback.
- **Human-centered design (HCD)**: A process that grounds decisions in research with real users and iterates on designs through testing.
- **Design thinking**: A problem-solving framework usually described in phases such as empathize, define, ideate, prototype, and test.
- **Double Diamond**: A process model with two rounds of divergent then convergent thinking: discover and define the problem, then develop and deliver the solution.
- **Discovery phase**: Early project work that clarifies the problem, users, constraints, and success measures before design begins.
- **Stakeholder interview**: A conversation with someone who has influence over or interest in the project, used to surface goals, constraints, and assumptions.
- **User interview**: A one-on-one research session that explores a person's behaviors, needs, and pain points in their own words.
- **Contextual inquiry**: Observing and interviewing people in the place where they actually do the work being studied.
- **Diary study**: A longitudinal method where participants log experiences over days or weeks.
- **Survey**: A questionnaire that gathers self-reported data from many people; good for attitudes, weak for actual behavior.
- **Persona**: A research-based archetype of a user segment, with goals, behaviors, and frustrations. A *proto-persona* is an assumption-based draft made before research.
- **Jobs to be done (JTBD)**: A framing that describes the progress a person is trying to make ("When I…, I want to…, so I can…") rather than their demographics.
- **Empathy map**: A canvas that sorts what a user says, thinks, does, and feels.
- **Customer journey map**: A timeline of a user's steps, touchpoints, emotions, and pain points across an experience.
- **Service blueprint**: A journey map extended with the backstage people, systems, and processes that support each step.
- **User flow**: A diagram of the paths a user takes through screens to finish a task.
- **Task analysis**: Breaking a goal into the steps and decisions a user goes through to reach it.
- **Competitive analysis**: A structured review of how competing products solve the same problem.
- **Heuristic evaluation**: An expert review that checks an interface against established usability principles, most often Jakob Nielsen's 10 heuristics.
- **Nielsen's 10 usability heuristics**: Visibility of system status; match between system and the real world; user control and freedom; consistency and standards; error prevention; recognition rather than recall; flexibility and efficiency of use; aesthetic and minimalist design; help users recognize, diagnose, and recover from errors; help and documentation.
- **Cognitive walkthrough**: An inspection method where evaluators step through a task as a new user and ask whether each action is obvious.
- **Usability testing**: Watching representative users attempt realistic tasks to find where the design fails them. Can be *moderated* or *unmoderated*, *remote* or *in person*.
- **Think-aloud protocol**: Asking test participants to narrate their thoughts while they work.
- **Task success rate**: The share of participants who complete a task correctly.
- **Time on task**: How long a task takes; useful for comparing designs.
- **System Usability Scale (SUS)**: A 10-item questionnaire that yields a 0–100 usability score; around 68 is commonly cited as average.
- **Net Promoter Score (NPS)**: A loyalty metric from the question "How likely are you to recommend…?" on a 0–10 scale.
- **Single Ease Question (SEQ)**: A one-question post-task rating of difficulty, usually on a 7-point scale.
- **A/B test**: Showing two variants to randomly split traffic and comparing a target metric. A *multivariate test* varies several elements at once.
- **Statistical significance**: How unlikely an observed difference would be if there were no real effect; required before trusting A/B results.
- **Card sorting**: Participants group content items into categories. *Open* sorts let them name groups; *closed* sorts use given categories.
- **Tree testing**: Participants find items in a text-only version of a site hierarchy to validate navigation labels and structure.
- **First-click test**: Measures where users click first to begin a task; a correct first click strongly predicts task success.
- **Five-second test**: Shows a design briefly, then asks what people remember, to judge clarity of message and hierarchy.
- **Eye tracking / heatmap**: Visualizations of where users look or click. *Scroll maps* show how far people scroll.
- **F-pattern / Z-pattern**: Common scanning shapes on text-heavy and sparse pages, respectively.
- **Mental model**: A user's belief about how a system works; designs fail when they conflict with it.
- **Affordance**: A property that suggests how an object can be used. A *signifier* is the visible cue that communicates it.
- **Cognitive load**: The mental effort a design demands. Designers reduce *extraneous* load (caused by the interface) so users can spend effort on the task.
- **Hick's law**: Decision time grows with the number and complexity of choices.
- **Fitts's law**: The time to reach a target depends on its distance and size; big, close targets are faster.
- **Jakob's law**: Users spend most of their time on other sites, so they expect yours to work the same way.
- **Miller's law**: Working memory holds a limited number of chunks; often misapplied as a hard "7±2 menu items" rule.
- **Aesthetic-usability effect**: People perceive attractive designs as easier to use.
- **Progressive disclosure**: Showing only what's needed now and revealing advanced options on demand.
- **Wireframe**: A low-fidelity layout of a screen showing structure and content priority without visual styling.
- **Mockup**: A static, high-fidelity visual design of a screen.
- **Prototype**: An interactive simulation of a product. *Low-fidelity* (paper, clickable wireframes) tests concepts; *high-fidelity* tests details.
- **Design critique**: A structured review of work against goals, not personal taste.
- **Design handoff**: Passing finished designs, specs, assets, and tokens to developers.
- **Minimum viable product (MVP)**: The smallest release that tests a core hypothesis with real users.
- **Key performance indicator (KPI)**: A metric tied to a business or user goal, such as conversion rate or retention.
- **Conversion rate**: The share of visitors who complete a target action.
- **Bounce rate / engagement rate**: In analytics, the share of sessions with no meaningful interaction, or its inverse.
- **Funnel**: The sequence of steps toward a conversion, analyzed for where users drop off.
- **HEART framework**: Google's UX metrics set: Happiness, Engagement, Adoption, Retention, Task success.

## 2. Information architecture and navigation

- **Information architecture (IA)**: The organization, labeling, and structure of content so people can find and understand it.
- **Content inventory**: A full list of a site's existing pages and assets. A *content audit* adds a judgment of quality and relevance.
- **Taxonomy**: A controlled hierarchy of categories used to classify content.
- **Ontology**: A richer model of concepts and the relationships among them.
- **Metadata**: Data describing content (author, date, topic) used for filtering, search, and SEO.
- **Faceted navigation / faceted search**: Filtering a collection by several independent attributes at once, such as size, price, and color.
- **Sitemap (IA)**: A diagram of a site's page hierarchy. Not the same as an XML sitemap for search engines.
- **Global navigation**: Site-wide primary links, usually in the header.
- **Local navigation**: Links within the current section.
- **Utility navigation**: Secondary links such as sign in, cart, language, or help.
- **Breadcrumbs**: A trail showing the current page's position in the hierarchy, with links to each ancestor.
- **Mega menu**: A large dropdown panel showing many grouped links at once.
- **Hamburger menu**: A three-line icon that reveals hidden navigation; saves space but lowers discoverability.
- **Tab bar / bottom navigation**: Persistent primary destinations at the bottom of a mobile screen.
- **Hub-and-spoke**: A structure where users return to a central page between tasks.
- **Wayfinding**: Cues that tell users where they are, where they can go, and how to get back.
- **Information scent**: How strongly a link label signals that the content users want is behind it.
- **Labeling system**: The consistent words used for navigation, headings, and links.
- **Pagination**: Splitting a long list across numbered pages. Alternatives include *infinite scroll* and a *load more* button.
- **Search results page (SERP, on-site)**: The page listing results for an internal search, ideally with filters, sorting, and spelling tolerance.
- **Zero-results page**: What users see when a search finds nothing; should suggest alternatives.
- **Landing page**: A page built for one campaign or entry point with a single primary goal.
- **Hero section**: The large, prominent area at the top of a page, often with a headline, image, and primary call to action.
- **Above the fold**: Content visible without scrolling; a print-era term that still matters for first impressions, though users do scroll.
- **Call to action (CTA)**: A control that prompts the key action, such as "Start free trial."

## 3. Interaction design and UI patterns

- **Interaction design (IxD)**: Designing how a product behaves in response to user actions.
- **Microinteraction**: A small, single-purpose moment such as a like animation or a toggle switch, made of trigger, rules, feedback, and loops or modes.
- **Feedback**: The system's response that confirms an action was received or completed.
- **State**: A distinct condition of a component: default, hover, focus, active (pressed), disabled, selected, loading, error, empty, or success.
- **Empty state**: What a screen shows before there is data; a chance to guide first use.
- **Skeleton screen**: A placeholder outline of the layout shown while content loads.
- **Spinner / progress indicator**: Shows that work is happening. *Determinate* indicators show how much is done; *indeterminate* ones don't.
- **Optimistic UI**: Showing the result of an action immediately and rolling it back if the server fails.
- **Toast / snackbar**: A brief, non-blocking message that appears and disappears on its own.
- **Modal dialog**: A window that blocks interaction with the rest of the page until it is dismissed. A *non-modal* dialog does not block.
- **Drawer / sheet**: A panel that slides in from an edge. A *bottom sheet* slides up on mobile.
- **Popover**: A floating panel anchored to a trigger, for extra content or actions.
- **Tooltip**: A small label shown on hover or focus that describes a control; shouldn't hold essential information.
- **Dropdown / select**: A control that reveals a list of options.
- **Combobox**: A text input combined with a list of suggestions or options.
- **Autocomplete / typeahead**: Suggestions that update as the user types.
- **Accordion**: Stacked headers that expand and collapse sections of content.
- **Tabs**: Peer sections of content switched by a row of labels, with only one visible at a time.
- **Carousel / slider**: Rotating panels of content; often low engagement and hard to make accessible.
- **Card**: A contained block that groups related content and actions about one item.
- **Chip / tag / pill**: A compact element for a filter, attribute, or choice.
- **Badge**: A small marker showing a count or status.
- **Toggle / switch**: A control for an immediate on/off setting.
- **Checkbox / radio button**: Checkboxes allow several independent choices; radio buttons allow exactly one from a group.
- **Stepper / wizard**: A multi-step flow with progress shown.
- **Inline validation**: Checking form input as the user goes, usually after they leave a field.
- **Destructive action**: An irreversible action such as delete, which should be visually distinct and confirmed or undoable.
- **Undo**: Letting users reverse an action, often better than a confirmation dialog.
- **Affordance cues**: Shadows, underlines, and shapes that signal clickability.
- **Dark pattern / deceptive pattern**: A design that tricks users into actions against their interest, such as hidden costs or "confirmshaming."
- **Gestural interface**: Interaction through swipe, pinch, long press, and other touch gestures.
- **Hover intent**: Delaying hover effects briefly so menus don't open when the pointer merely passes over.
- **Responsive feedback timing**: Rough limits for perceived responsiveness: about 0.1 second feels instant, about 1 second keeps flow, and about 10 seconds is the limit of attention.
- **Motion design**: Purposeful animation that explains change, such as transitions, easing, and choreography.
- **Easing**: The acceleration curve of an animation, such as ease-in, ease-out, or a custom cubic-bezier.
- **Reduced motion**: A user setting asking for less animation; sites should honor it (see `prefers-reduced-motion`).

## 4. Visual design, layout, and design systems

- **Visual hierarchy**: Arranging size, color, contrast, and placement so the most important things are noticed first.
- **Gestalt principles**: Perception rules such as proximity, similarity, closure, continuity, figure-ground, and common region that explain how people group elements.
- **Whitespace / negative space**: Empty space around and between elements, used for grouping, focus, and breathing room.
- **Alignment**: Placing elements along shared edges or axes to create order.
- **Contrast (visual)**: Difference in color, size, or weight that separates elements and creates emphasis.
- **Balance**: The distribution of visual weight. *Symmetrical* is formal; *asymmetrical* is dynamic.
- **Rhythm / repetition**: Consistent spacing and repeated motifs that make a layout feel coherent.
- **Grid system**: Columns, gutters, and margins that structure a layout. Common web grids use 12 columns.
- **Gutter**: Space between grid columns.
- **Baseline grid**: A vertical rhythm where text lines sit on a shared interval.
- **Spacing scale**: A limited set of spacing values, often multiples of 4 or 8 pixels.
- **8-point grid**: A convention of sizing and spacing everything in multiples of 8 px (with 4 px for fine adjustments).
- **Responsive web design (RWD)**: Layouts that adapt to the viewport with fluid grids, flexible media, and media queries.
- **Adaptive design**: Serving distinct fixed layouts for specific screen sizes.
- **Mobile-first**: Designing and writing CSS for small screens first, then enhancing for larger ones.
- **Breakpoint**: A width where a layout changes. Best chosen where the content breaks, not by device.
- **Fluid layout**: Sizing in relative units so the layout scales continuously.
- **Intrinsic design**: Layouts that size themselves from their content and available space using modern CSS (Grid, `min()`, `clamp()`, container queries).
- **Viewport**: The visible area of the page in the browser window.
- **Fold**: See *above the fold*.
- **Bento grid**: A layout of differently sized rectangular tiles, like a bento box.
- **Atomic design**: Brad Frost's model of building interfaces from atoms, molecules, organisms, templates, and pages.
- **Design system**: A shared set of principles, components, patterns, tokens, guidelines, and code that keeps products consistent.
- **Style guide**: Rules for visual and editorial style; a subset of a design system.
- **Pattern library / component library**: A collection of reusable UI pieces with documentation and code.
- **Design tokens**: Named values for design decisions (color, spacing, type size, radius, shadow) shared between design tools and code. Often layered as *primitive* (raw values), *semantic* (purpose, like `color-text-error`), and *component* tokens. The W3C Design Tokens Community Group publishes a standard JSON format *(evolving)*.
- **Theming**: Swapping token values to produce variants such as dark mode or brand themes.
- **Dark mode**: A color scheme with light text on dark backgrounds, usually following the system setting.
- **Elevation**: Perceived depth shown through shadows or tone, used to indicate layering.
- **Border radius**: The rounding of corners.
- **Iconography**: The style and set of icons used. Icons should have a consistent stroke, grid, and metaphor, and usually need text labels.
- **Illustration style**: The visual language of drawings, such as flat, isometric, or hand-drawn.
- **Brand identity**: Logo, colors, type, imagery, and voice that make a brand recognizable.
- **Mood board**: A collage of references that sets a visual direction.
- **Style tile**: A lightweight deliverable showing type, color, and UI elements without full page layouts.
- **Skeuomorphism**: Imitating real-world materials and objects in UI.
- **Flat design**: A style without textures, gradients, or shadows.
- **Material Design**: Google's design system based on surfaces, elevation, and motion.
- **Human Interface Guidelines (HIG)**: Apple's design guidance for its platforms.
- **Neumorphism**: Soft extruded shapes made with paired light and dark shadows; often fails on contrast.
- **Glassmorphism**: Frosted, translucent panels made with background blur.
- **Brutalism (web)**: A raw, unpolished aesthetic that exposes structure on purpose.
- **Pixel-perfect**: Matching a mockup exactly; often traded off against responsive flexibility.
- **Redlines / specs**: Annotated measurements for spacing, sizes, and colors given to developers.
- **Figma / Sketch / Adobe XD / Penpot**: Interface design tools. Figma terms include *frames*, *components*, *variants*, *auto layout*, *variables*, *Dev Mode*, and *libraries*.
- **Asset export**: Producing images and icons at the right formats and resolutions (1x, 2x, 3x) for code.

## 5. Color

- **Color model**: A way of describing color numerically, such as RGB, HSL, HWB, LAB, LCH, OKLAB, or OKLCH.
- **RGB / hex**: Red, green, and blue channels, often written as hex codes like `#1A73E8`.
- **HSL**: Hue, saturation, and lightness; easy to reason about but not perceptually uniform.
- **OKLCH / OKLAB**: Perceptually uniform color spaces now supported in CSS, where equal changes in lightness look equal. Good for generating palettes.
- **Color gamut**: The range of colors a device or space can show. *sRGB* is the web default; *Display P3* is wider and common on modern screens.
- **Hue / saturation (chroma) / lightness (value)**: The three perceptual dimensions of a color.
- **Tint / shade / tone**: A color mixed with white, black, or gray.
- **Color harmony**: Pleasing combinations: *monochromatic*, *analogous*, *complementary*, *split-complementary*, *triadic*, *tetradic*.
- **60-30-10 rule**: A rule of thumb for proportions of dominant, secondary, and accent colors.
- **Primary / secondary / accent color**: Brand colors in order of prominence.
- **Neutral palette**: Grays and near-grays used for text, backgrounds, and borders.
- **Semantic colors**: Colors with fixed meanings: success (green), warning (amber), error or danger (red), info (blue).
- **Color scale / ramp**: A set of steps of one hue from light to dark, often labeled 50–950.
- **Contrast ratio**: A measure of luminance difference between two colors, from 1:1 to 21:1, used by WCAG.
- **APCA**: Accessible Perceptual Contrast Algorithm, a newer contrast model that accounts for font size and polarity; under discussion for WCAG 3 *(evolving)*.
- **Color blindness / color vision deficiency**: Reduced ability to distinguish certain hues, most often red and green (protanopia, deuteranopia) and less often blue and yellow (tritanopia).
- **Use of color**: The WCAG rule that color must not be the only way information is conveyed.

## 6. Typography

- **Typeface vs. font**: A typeface is the design (e.g., Inter); a font is a specific file or style of it (Inter Bold Italic).
- **Font family**: A group of related styles of one typeface.
- **Serif / sans-serif**: Typefaces with or without small strokes at letter ends.
- **Slab serif**: Serifs that are thick and block-like.
- **Monospace**: Every character takes the same width; used for code.
- **Display typeface**: A face designed for large sizes such as headlines.
- **Script / handwritten**: Faces that imitate handwriting; use sparingly.
- **Weight**: Stroke thickness, from Thin (100) to Black (900); Regular is 400 and Bold is 700.
- **Style**: Upright (roman) or italic. *Oblique* is a slanted roman rather than a redrawn italic.
- **Width / stretch**: Condensed to expanded letter widths.
- **Variable font**: One font file with continuous axes such as weight, width, slant, and optical size.
- **Optical size**: Adjusting letter design for the size it will be shown at.
- **Type scale**: A set of sizes related by a ratio, such as 1.25 (major third) or 1.333 (perfect fourth).
- **Modular scale**: A type scale built from a ratio and a base size.
- **Fluid typography**: Text sizes that scale smoothly with the viewport, usually with CSS `clamp()`.
- **Font size units**: `px`, `rem` (relative to root font size), `em` (relative to parent), and viewport units.
- **Leading / line height**: Vertical distance between lines of text; body text usually reads well around 1.4–1.6.
- **Tracking / letter spacing**: Uniform spacing between all letters.
- **Kerning**: Adjusting space between specific pairs of letters, such as "AV."
- **Measure / line length**: Characters per line; about 45–75 is a common comfortable range for body text.
- **x-height**: The height of lowercase letters without ascenders; a large x-height reads well at small sizes.
- **Cap height**: The height of capital letters.
- **Ascender / descender**: Parts of letters that rise above the x-height (b, d) or drop below the baseline (g, p).
- **Baseline**: The line that letters sit on.
- **Counter**: The enclosed or partly enclosed space in letters such as o and e.
- **Glyph**: A single drawn character or symbol in a font.
- **Ligature**: Two or more letters joined into one glyph, such as fi.
- **OpenType features**: Optional font behaviors such as small caps, old-style or tabular numerals, and stylistic sets, enabled with `font-feature-settings` or `font-variant-*`.
- **Tabular numerals**: Equal-width digits that align in columns of numbers.
- **Hierarchy (typographic)**: Distinguishing headings, subheads, body, and captions through size, weight, and spacing.
- **Rag**: The uneven edge of left-aligned text. A good rag avoids sharp, distracting shapes.
- **Widow / orphan**: A lone short line or word at the top or bottom of a column or paragraph. CSS `text-wrap: balance` and `text-wrap: pretty` help prevent them.
- **Justification**: Text aligned to both edges; can create uneven gaps ("rivers") on the web.
- **Hyphenation**: Breaking words at line ends, controlled with CSS `hyphens`.
- **Drop cap**: A large initial letter at the start of a paragraph (CSS `initial-letter`).
- **Web font**: A font downloaded by the browser, usually in WOFF2 format.
- **@font-face**: The CSS rule that defines a web font.
- **font-display**: Controls how text renders while a web font loads (`swap`, `optional`, `fallback`, `block`).
- **FOIT / FOUT**: Flash of invisible text and flash of unstyled text, two ways text can misbehave while fonts load.
- **Font subsetting**: Removing unused glyphs from a font file to shrink it.
- **System font stack**: Using fonts already on the user's device for speed, e.g. `system-ui`.
- **Font pairing**: Combining typefaces, usually with clear contrast such as a serif heading and a sans-serif body.
- **Readability vs. legibility**: Legibility is how easily characters are told apart; readability is how easily text as a whole is read.

## 7. Accessibility

- **Accessibility (a11y)**: Designing and building so people with disabilities can perceive, understand, navigate, and interact with the web. "a11y" stands for the 11 letters between a and y.
- **Inclusive design**: Designing for the full range of human diversity, including permanent, temporary, and situational limitations.
- **WCAG**: Web Content Accessibility Guidelines from the W3C. WCAG 2.2 (October 2023) is the current Recommendation.
- **POUR**: WCAG's four principles: Perceivable, Operable, Understandable, Robust.
- **Success criterion (SC)**: A testable WCAG requirement, numbered like 1.4.3.
- **Conformance levels**: A (minimum), AA (the usual legal and policy target), and AAA (enhanced).
- **WCAG 2.2 additions**: 2.4.11 Focus Not Obscured (Minimum, AA), 2.4.12 Focus Not Obscured (Enhanced, AAA), 2.4.13 Focus Appearance (AAA), 2.5.7 Dragging Movements (AA), 2.5.8 Target Size (Minimum, AA), 3.2.6 Consistent Help (A), 3.3.7 Redundant Entry (A), 3.3.8 Accessible Authentication (Minimum, AA), and 3.3.9 Accessible Authentication (Enhanced, AAA). 4.1.1 Parsing was made obsolete.
- **WCAG 3 (W3C Accessibility Guidelines 3.0)** *(evolving)*: A Working Draft (latest updates in 2026) with a new structure of guidelines, requirements, and assertions, and a different conformance model. It is expected to take several more years to finish, and WCAG 2 stays in use well beyond that.
- **Section 508**: US federal accessibility requirements, which reference WCAG 2.0 AA.
- **ADA**: Americans with Disabilities Act; frequently applied to websites through lawsuits and, for state and local governments, a 2024 rule adopting WCAG 2.1 AA.
- **European Accessibility Act (EAA)**: An EU law in force from June 2025 covering many consumer digital products and services, with EN 301 549 as its technical standard.
- **EN 301 549**: The European ICT accessibility standard, which incorporates WCAG.
- **VPAT / ACR**: Voluntary Product Accessibility Template, filled in to produce an Accessibility Conformance Report.
- **Assistive technology (AT)**: Tools such as screen readers, magnifiers, switch devices, voice control, and refreshable braille displays.
- **Screen reader**: Software that reads the interface aloud or to braille. Major ones are JAWS, NVDA, VoiceOver, TalkBack, and Narrator.
- **Accessibility tree**: The browser's model of the page, with each element's role, name, state, and value, which assistive technology reads.
- **Accessible name**: The text that assistive technology announces for an element, from its content, label, `alt`, or ARIA attributes.
- **Role / name / state / value**: The properties every interactive element must expose correctly (WCAG 4.1.2).
- **WAI-ARIA**: Accessible Rich Internet Applications, attributes that add roles, states, and properties for custom widgets.
- **First rule of ARIA**: Use a native HTML element with built-in semantics whenever one exists instead of adding ARIA. Bad ARIA is worse than none.
- **ARIA Authoring Practices Guide (APG)**: W3C patterns showing the expected keyboard and ARIA behavior for widgets like tabs, menus, and dialogs.
- **Landmark**: A page region exposed to AT, such as banner (`header`), navigation, main, complementary (`aside`), and contentinfo (`footer`).
- **Live region**: An area whose updates are announced automatically (`aria-live="polite"` or `"assertive"`, or `role="status"`).
- **Alternative text (alt text)**: A text replacement for an image. Decorative images get empty `alt=""`.
- **Long description**: A fuller explanation for complex images like charts.
- **Captions / transcripts / audio description**: Text for spoken audio, a full text version, and narration of important visuals, respectively.
- **Color contrast minimums**: WCAG AA requires 4.5:1 for normal text, 3:1 for large text (about 24 px regular or 18.66 px bold), and 3:1 for UI components and meaningful graphics. AAA requires 7:1 for normal text.
- **Keyboard accessibility**: Every function must work with a keyboard alone, without traps.
- **Focus**: Which element currently receives keyboard input.
- **Focus indicator / focus ring**: The visible outline on the focused element. Never remove it without a replacement; `:focus-visible` shows it only for keyboard-style focus.
- **Focus order / tab order**: The sequence focus moves in, which should follow a logical reading order.
- **Focus management**: Moving focus deliberately in scripts, such as into a dialog when it opens and back to the trigger when it closes.
- **Focus trap**: Keeping focus inside a modal while it is open. A *keyboard trap* is the bug where focus can't leave a component.
- **tabindex**: `0` adds an element to tab order, `-1` makes it focusable only from scripts, and positive values should be avoided.
- **Roving tabindex**: A technique where one item in a widget group is tabbable and arrow keys move between items.
- **Skip link**: A "Skip to main content" link at the top of the page for keyboard users.
- **Target size**: The size of clickable areas. WCAG 2.2 AA asks for at least 24 × 24 CSS px (or enough spacing); 44 × 44 is the AAA and platform-guideline figure.
- **Reflow**: Content must work at 320 CSS px wide (equivalent to 400% zoom) without two-dimensional scrolling.
- **Text resize / text spacing**: Text must stay usable at 200% zoom and when users increase line, letter, word, and paragraph spacing.
- **Motion sensitivity / vestibular disorders**: Conditions where motion can cause dizziness or nausea, which is why animation should respect reduced-motion settings.
- **Seizure thresholds**: Content must not flash more than three times per second.
- **Cognitive accessibility**: Supporting people with memory, attention, and learning differences through plain language, consistency, and forgiving forms.
- **Plain language**: Writing that readers can understand the first time they read it.
- **Accessible authentication**: Not forcing users to memorize or transcribe information to log in; allowing paste and password managers helps.
- **Visually hidden / screen-reader-only text**: Text hidden visually but still announced, using a "sr-only" CSS pattern.
- **`aria-hidden` / `inert`**: Remove content from the accessibility tree, or make a region non-interactive and hidden from AT.
- **Accessibility audit**: A systematic review combining automated tools (axe, Lighthouse, WAVE) with manual and assistive-technology testing. Automated tools catch only a fraction of issues.
- **Accessibility overlay**: A third-party script that claims to fix accessibility automatically; widely criticized by practitioners as ineffective.

## 8. HTML and semantics

- **HTML (HyperText Markup Language)**: The language that structures web content. The current specification is the WHATWG HTML Living Standard.
- **WHATWG**: The group that maintains the HTML and DOM living standards.
- **W3C**: The World Wide Web Consortium, which publishes CSS, accessibility, and many other web standards.
- **Element / tag / attribute**: An element is a component like a paragraph; tags mark its start and end; attributes add settings (`<a href="…">`).
- **Void element**: An element with no content or closing tag, like `<img>`, `<br>`, and `<input>`.
- **DOCTYPE**: `<!DOCTYPE html>` puts the browser in standards mode.
- **Semantic HTML**: Using elements for their meaning (`<button>`, `<nav>`, `<article>`) rather than generic `<div>` and `<span>`.
- **Document outline / heading hierarchy**: Using `<h1>`–`<h6>` in logical order to structure a page.
- **Sectioning elements**: `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`.
- **Block vs. inline**: Block elements start on a new line and fill the width; inline elements flow within text.
- **Global attributes**: Attributes usable on any element, such as `id`, `class`, `lang`, `hidden`, `title`, `tabindex`, and `data-*`.
- **`data-*` attributes**: Custom attributes for storing data on elements for scripts and CSS.
- **Head metadata**: `<title>`, `<meta charset>`, `<meta name="viewport">`, `<link rel="…">`, and similar tags in `<head>`.
- **Viewport meta tag**: `<meta name="viewport" content="width=device-width, initial-scale=1">`, required for responsive layouts on mobile.
- **Form controls**: `<form>`, `<input>` (with types like email, tel, number, date), `<select>`, `<textarea>`, `<button>`, `<label>`, `<fieldset>`, and `<legend>`.
- **`autocomplete` attribute**: Hints for browsers and password managers, like `email`, `current-password`, and `postal-code`.
- **`inputmode` / `enterkeyhint`**: Hints for which on-screen keyboard to show and what its Enter key says.
- **Constraint validation**: Built-in validation via `required`, `pattern`, `min`, `max`, and `type`.
- **`<dialog>`**: A native modal or non-modal dialog element with built-in focus handling via `showModal()`.
- **Popover API**: The `popover` attribute, which makes an element a top-layer popup with light dismiss and no JavaScript needed. Baseline since 2025.
- **`<details>` / `<summary>`**: A native disclosure (expand and collapse) widget.
- **Top layer**: A browser layer above all other content, used by dialogs, popovers, and fullscreen elements, free of z-index issues.
- **Responsive images**: `srcset` and `sizes` let the browser pick a resolution; `<picture>` with `<source>` lets you switch formats or crops.
- **Lazy loading**: `loading="lazy"` delays loading off-screen images and iframes.
- **`<figure>` / `<figcaption>`**: A self-contained illustration with its caption.
- **`<template>` / `<slot>`**: Inert markup for scripts to clone, and placeholders inside web components.
- **`<iframe>`**: Embeds another page. The `sandbox` attribute restricts what it can do.
- **`<canvas>` / SVG**: Pixel-based scriptable drawing vs. resolution-independent vector graphics written in XML.
- **Microdata / RDFa / JSON-LD**: Ways to embed structured data. JSON-LD is preferred for SEO.
- **Character encoding**: UTF-8 is the standard; declare it with `<meta charset="utf-8">`.
- **Entities**: Escape codes like `&amp;` and `&nbsp;` for reserved or invisible characters.
- **Validation (markup)**: Checking HTML against the spec, for example with the W3C Nu validator.
- **DOM (Document Object Model)**: The live tree of objects the browser builds from HTML, which scripts read and change.
- **Shadow DOM**: An encapsulated DOM subtree attached to an element, isolating its markup and styles.
- **Web components**: Reusable custom elements built from Custom Elements, Shadow DOM, and HTML templates.
- **Declarative Shadow DOM**: Defining shadow roots in HTML (`<template shadowrootmode>`), which enables server rendering of web components.
- **Progressive enhancement**: Starting with working HTML and adding CSS and JavaScript as layers, so the core works everywhere.
- **Graceful degradation**: Building for capable browsers first and making sure older ones still get a usable fallback.

## 9. CSS

- **CSS (Cascading Style Sheets)**: The language that styles and lays out HTML. It evolves as separately versioned modules rather than one "CSS4."
- **Selector**: A pattern that targets elements: type, class (`.btn`), ID (`#main`), attribute (`[type="email"]`), pseudo-class (`:hover`), pseudo-element (`::before`), and combinators (descendant, `>`, `+`, `~`).
- **Declaration / rule / property / value**: `color: red;` is a declaration; a selector plus a block of declarations is a rule.
- **Cascade**: The algorithm that decides which declaration wins, based on origin, importance, cascade layers, specificity, scope, and order.
- **Specificity**: The weight of a selector, often written as (IDs, classes, types).
- **Inheritance**: Some properties, such as color and font, pass from parent to child by default.
- **`!important`**: Raises a declaration's priority; a sign of specificity trouble when overused.
- **Cascade layers (`@layer`)**: Named layers that give explicit control over which groups of styles win, regardless of specificity.
- **`@scope`**: Limits styles to a subtree with optional lower bounds *(evolving support)*.
- **CSS nesting**: Writing child rules inside parent rules natively, as preprocessors allowed. Baseline.
- **Custom properties (CSS variables)**: Variables like `--brand: #0a5;` used with `var(--brand)`. `@property` registers typed, animatable ones.
- **Box model**: Every element is a box of content, padding, border, and margin.
- **`box-sizing: border-box`**: Makes width include padding and border; a near-universal reset.
- **Margin collapse**: Adjacent vertical margins combining into one.
- **Display**: Sets how a box behaves: `block`, `inline`, `inline-block`, `flex`, `grid`, `none`, `contents`.
- **Normal flow**: The default layout of block and inline boxes.
- **Positioning**: `static`, `relative`, `absolute`, `fixed`, and `sticky`.
- **Stacking context / z-index**: Rules for which elements paint on top. New stacking contexts come from positioning with z-index, opacity, transforms, and more.
- **Containing block**: The box that percentages and absolute positions are measured against.
- **Flexbox**: One-dimensional layout along a row or column, with `justify-content`, `align-items`, `flex-grow`, `flex-shrink`, `flex-basis`, `gap`, and `flex-wrap`.
- **CSS Grid**: Two-dimensional layout with rows and columns: `grid-template-columns`, the `fr` unit, `repeat()`, `minmax()`, `auto-fit` / `auto-fill`, named areas, and line placement.
- **Subgrid**: Lets a nested grid align to its parent's tracks. Baseline.
- **Masonry layout** *(evolving)*: A Pinterest-style packed grid being standardized in CSS (discussed as "grid lanes" or masonry in grid).
- **Multi-column layout**: Flowing text into columns with `columns`.
- **Media query**: Applies styles based on device or user features (`@media (min-width: 48rem)`), including ranges like `(width >= 600px)`.
- **User preference media features**: `prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`, `forced-colors`, `prefers-reduced-transparency`.
- **Container queries**: Styles that respond to a parent container's size (`@container`) instead of the viewport. *Style queries* respond to a container's custom property values. Size queries are Baseline.
- **Container query units**: `cqw`, `cqh`, `cqi`, `cqb`, relative to the container.
- **`:has()`**: A relational "parent selector" that matches an element based on its descendants or siblings. Baseline.
- **`:is()` / `:where()`**: Group selectors. `:where()` adds zero specificity.
- **`:focus-visible` / `:focus-within`**: Focus styles shown only when useful, and styling a parent when a child has focus.
- **Logical properties**: Direction-agnostic properties like `margin-inline`, `padding-block`, and `inset-inline-start` that adapt to writing direction.
- **Units**: Absolute (`px`), relative (`em`, `rem`, `%`, `ch`, `ex`, `lh`), and viewport (`vw`, `vh`, plus `svh`, `lvh`, `dvh` for mobile's small, large, and dynamic viewports).
- **Math functions**: `calc()`, `min()`, `max()`, `clamp()`, plus trigonometric and rounding functions.
- **Color functions**: `rgb()`, `hsl()`, `oklch()`, `color-mix()`, relative color syntax, and `light-dark()`.
- **`color-scheme`**: Tells the browser which light or dark schemes a page supports so built-in controls match.
- **Transforms**: `translate`, `rotate`, `scale`, and `skew`, applied without affecting layout.
- **Transitions**: Animate property changes between states. `@starting-style` and `transition-behavior: allow-discrete` allow entry and exit transitions, including to and from `display: none`.
- **Animations / keyframes**: Multi-step animations defined with `@keyframes`.
- **Scroll-driven animations**: Animations tied to scroll position (`animation-timeline: scroll()` or `view()`) *(evolving support)*.
- **View Transitions API**: Animated transitions between DOM states or between pages (cross-document view transitions). Same-document transitions are Baseline as of 2025.
- **Anchor positioning**: Positioning an element relative to another "anchor" element in pure CSS (`anchor-name`, `position-anchor`, `position-try`), ideal for tooltips and popovers *(evolving support)*.
- **Scroll snap**: Snapping scroll positions to items, useful for carousels.
- **`content-visibility`**: Skips rendering work for off-screen content to speed up pages. Baseline since 2025.
- **`aspect-ratio`**: Keeps a box at a set width-to-height ratio.
- **`object-fit` / `object-position`**: Control how images and video fill their box.
- **Filters / blend modes / backdrop-filter**: Visual effects such as blur, grayscale, mix-blend-mode, and frosted-glass backgrounds.
- **Clip-path / masks**: Cut elements into shapes or apply alpha masks.
- **Reset / normalize**: Base stylesheets that remove or even out browser default styles.
- **User agent stylesheet**: The browser's built-in default styles.
- **Methodologies**: Naming and organization systems such as BEM (Block__Element--Modifier), OOCSS, SMACSS, ITCSS, and CUBE CSS.
- **Utility-first CSS**: Composing styles from single-purpose classes, as in Tailwind CSS.
- **CSS-in-JS**: Writing styles in JavaScript (styled-components, Emotion). Zero-runtime variants (vanilla-extract, Panda, StyleX) extract static CSS at build time.
- **CSS Modules**: Locally scoped class names generated at build time.
- **Preprocessor**: Languages that compile to CSS, such as Sass/SCSS and Less. **PostCSS** transforms CSS with plugins such as Autoprefixer.
- **Vendor prefix**: Browser-specific prefixes like `-webkit-`, mostly handled by tooling now.
- **Feature query (`@supports`)**: Applies styles only if the browser supports a feature.
- **Critical CSS**: The minimal CSS needed to render above-the-fold content, inlined to speed first paint.
- **Forced colors mode**: Windows High Contrast and similar modes that override page colors; test with `forced-colors: active`.

## 10. JavaScript and browser APIs

- **JavaScript (JS)**: The web's programming language, standardized as ECMAScript (ES), with a new edition each year (ES2015 or ES6 was the big modernization).
- **TC39**: The committee that evolves ECMAScript through staged proposals (Stage 0–4).
- **TypeScript**: A typed superset of JavaScript that compiles to JS. Node.js can now run many TypeScript files directly by stripping types.
- **Runtime**: An environment that runs JS: browsers, Node.js, Deno, Bun, and edge runtimes.
- **Engine**: The JS executor inside a runtime, such as V8 (Chrome, Node), SpiderMonkey (Firefox), or JavaScriptCore (Safari, Bun).
- **Event loop**: How JS handles asynchronous work on a single thread with a call stack, task queue, and microtask queue.
- **Main thread**: The thread that runs JS, style, layout, and paint; long tasks on it make pages unresponsive.
- **Long task**: Any main-thread task over 50 ms.
- **Promise / async–await**: Objects and syntax for asynchronous results.
- **Closure**: A function that remembers variables from the scope where it was created.
- **Hoisting**: Declarations moving to the top of their scope at run time; `let` and `const` have a "temporal dead zone."
- **Scope**: Where a variable is visible: global, function, block, or module.
- **`this`**: A context value that depends on how a function is called; arrow functions inherit it.
- **Prototype**: The object-inheritance mechanism behind JS classes.
- **ES modules (ESM)**: The standard module system with `import` and `export`. *CommonJS* (`require`) is Node's older system.
- **Import maps**: A browser feature mapping bare module names to URLs without a bundler.
- **Dynamic import**: `import()` loads a module on demand, enabling code splitting.
- **Event / event listener**: Signals like `click` and `input` handled with `addEventListener`.
- **Event bubbling / capturing**: Events travel down to the target (capture) and back up (bubble).
- **Event delegation**: Handling events for many children with one listener on a parent.
- **Debounce / throttle**: Limiting how often a function runs during rapid events like typing or scrolling.
- **Fetch API**: The modern way to make HTTP requests from JS.
- **AbortController**: Cancels fetches and other async operations.
- **JSON**: JavaScript Object Notation, the standard data interchange format.
- **AJAX**: Loading data without a full page reload; the original term for what Fetch now does.
- **Web Storage**: `localStorage` (persistent) and `sessionStorage` (per tab), simple key–value stores.
- **IndexedDB**: A browser database for larger structured data.
- **Cookies**: Small data sent with every request to a domain, used for sessions and tracking.
- **Web Workers**: Run scripts on background threads. *Service workers* are a special worker that proxies network requests for offline support and push notifications.
- **Cache API**: Storage for request–response pairs, used by service workers.
- **Intersection Observer**: Efficiently detects when elements enter the viewport (lazy loading, infinite scroll).
- **Resize Observer / Mutation Observer**: Detect element size changes and DOM changes.
- **History API / Navigation API**: Change the URL and handle navigation without full reloads; the Navigation API is the newer replacement.
- **URLPattern**: Matches URLs against patterns for routing. Baseline since 2025.
- **Web APIs**: Browser-provided interfaces such as Geolocation, Clipboard, Web Share, Notifications, Payment Request, WebAuthn, WebSockets, WebRTC, WebGL, WebGPU, Web Audio, and Screen Wake Lock.
- **WebAssembly (Wasm)**: A compact binary format that runs code compiled from languages like Rust and C++ at near-native speed in the browser.
- **Polyfill**: Code that adds a missing feature to older browsers.
- **Transpiling**: Converting newer JS or TS into older-compatible JS (Babel, SWC, esbuild).
- **Browser compatibility**: Whether features work across browsers, checked on MDN and caniuse.
- **Baseline**: A web.dev and MDN label for feature support. *Newly available* means it works in the latest versions of all core browsers (Chrome, Edge, Firefox, Safari); *widely available* means it has been newly available for 30 months.
- **Interop**: An annual cross-browser effort to fix compatibility in chosen focus areas.
- **Hydration**: Attaching JS event handlers and state to server-rendered HTML so it becomes interactive.
- **Virtual DOM**: An in-memory representation used by some frameworks to compute minimal DOM updates.
- **Signals**: Reactive values that update only the parts of the UI depending on them; used by Solid, Preact, Angular, Vue, and Svelte, and proposed for JS itself *(evolving)*.
- **State management**: How an app stores and shares data across components (Redux, Zustand, Pinia, context, signals, server state libraries like TanStack Query).

## 11. Frameworks, rendering, and architecture

- **Frontend / backend / full stack**: The browser-side UI, the server side (APIs, databases), and both.
- **Library vs. framework**: You call a library; a framework calls your code and sets the structure.
- **Component**: A reusable, self-contained piece of UI with its own markup, styles, and logic.
- **Props / state**: Inputs passed into a component vs. data a component owns and changes.
- **JSX**: HTML-like syntax inside JavaScript, used by React and others.
- **React**: A component library for UIs. Key terms include hooks (`useState`, `useEffect`), React Server Components (RSC), Suspense, and the React Compiler.
- **Next.js**: A React meta-framework with file-based routing, the App Router, server components, server actions, and multiple rendering modes.
- **Remix / React Router**: A React framework focused on web fundamentals (loaders, actions, forms); Remix merged into React Router v7.
- **Vue / Nuxt**: A progressive framework with single-file components and its meta-framework.
- **Svelte / SvelteKit**: A compiler-based framework (with "runes" for reactivity) and its meta-framework.
- **Angular**: Google's full framework using TypeScript, dependency injection, and signals.
- **Solid / Qwik / Preact / Lit**: Smaller or performance-focused options. Qwik uses *resumability* instead of hydration; Lit builds web components.
- **Astro**: A content-focused framework that ships zero JS by default and uses *islands*.
- **Meta-framework**: A framework built on a UI library that adds routing, data loading, rendering modes, and build setup.
- **Static site generator (SSG tool)**: Builds HTML files at build time; examples include Hugo, Eleventy (11ty), Jekyll, and Astro.
- **Rendering patterns**:
  - **CSR (client-side rendering)**: The browser builds the page from JS.
  - **SSR (server-side rendering)**: The server builds HTML for each request.
  - **SSG (static site generation)**: HTML is built ahead of time.
  - **ISR (incremental static regeneration)**: Static pages are rebuilt in the background after a set time or on demand.
  - **Streaming SSR**: The server sends HTML in chunks as data becomes ready.
  - **Partial prerendering**: A static shell with dynamic holes filled in by streaming.
  - **Islands architecture**: A mostly static page with isolated interactive components that hydrate independently.
  - **Partial / progressive / selective hydration**: Hydrating only some components, or in priority order.
- **SPA (single-page application)**: One HTML page where JS handles navigation.
- **MPA (multi-page application)**: Traditional sites with a new HTML document per navigation.
- **Routing**: Mapping URLs to views. *File-based routing* derives routes from the folder structure.
- **Jamstack**: An architecture of prebuilt markup served from a CDN plus APIs; the term has faded in favor of "static plus server functions."
- **Headless CMS**: A content management system that provides content through an API, with no built-in frontend (Contentful, Sanity, Strapi, Payload, headless WordPress).
- **Traditional CMS**: A CMS that also renders pages, such as WordPress, Drupal, or Joomla.
- **Website builder**: Hosted visual tools such as Webflow, Squarespace, Wix, and Framer.
- **E-commerce platform**: Shopify, WooCommerce, BigCommerce, and similar; *headless commerce* separates storefront from backend.
- **API (application programming interface)**: A defined way for software to talk.
  - **REST**: Resource-based HTTP APIs using verbs like GET, POST, PUT, PATCH, and DELETE.
  - **GraphQL**: A query language where clients ask for exactly the fields they need.
  - **tRPC / RPC**: Calling server functions directly with shared types.
  - **Webhook**: A server calling your URL when an event happens.
- **BFF (backend for frontend)**: A server layer tailored to one frontend's needs.
- **Microfrontends**: Splitting a frontend into independently deployed pieces owned by different teams.
- **Monorepo**: Many projects in one repository, managed with tools like Turborepo or Nx.
- **Serverless functions**: Code run on demand without managing servers (AWS Lambda, Vercel Functions, Netlify Functions).
- **Edge functions / edge runtime**: Lightweight functions run at CDN locations near users (Cloudflare Workers, Vercel Edge).
- **PWA (progressive web app)**: A website that can be installed and work offline, built with a web app manifest and a service worker.
- **Web app manifest**: A JSON file with a PWA's name, icons, colors, and display mode.
- **Accessibility, performance, and SEO trade-offs of CSR**: Client-only rendering can delay content and hurt crawlability, which is why SSR and SSG are common defaults.

## 12. Tooling, build, and testing

- **Package manager**: Installs dependencies: npm, pnpm, Yarn, Bun.
- **`package.json` / lockfile**: The project manifest of dependencies and scripts, and the file that pins exact installed versions.
- **Semantic versioning (semver)**: MAJOR.MINOR.PATCH version numbers; caret (`^`) and tilde (`~`) ranges.
- **Bundler**: Combines modules into files for the browser: Vite, webpack, Rollup, esbuild, Rolldown, Rspack, Parcel, Turbopack.
- **Vite**: A popular dev server and build tool with near-instant hot reload.
- **Dev server**: A local server for development with live reload.
- **HMR (hot module replacement)**: Swapping changed modules in the running app without a full reload.
- **Tree shaking**: Removing unused exports from bundles.
- **Code splitting**: Breaking a bundle into chunks loaded on demand.
- **Minification**: Shrinking code by removing whitespace and shortening names.
- **Source map**: A file that maps compiled code back to the original for debugging.
- **Linter**: Finds code problems: ESLint, Biome, Oxlint, Stylelint.
- **Formatter**: Enforces code style automatically: Prettier, Biome.
- **Type checking**: Static verification of types (TypeScript `tsc`).
- **Git / version control**: Tracking code history with commits, branches, merges, and pull requests.
- **CI/CD**: Continuous integration (automatically testing each change) and continuous delivery or deployment (automatically releasing it), e.g. GitHub Actions.
- **Unit test**: Tests one function or component in isolation (Vitest, Jest).
- **Integration test**: Tests several parts working together.
- **End-to-end (E2E) test**: Drives a real browser through user flows (Playwright, Cypress).
- **Component testing**: Rendering components and testing them like a user would (Testing Library).
- **Visual regression testing**: Comparing screenshots to catch unintended visual changes (Chromatic, Percy, Playwright snapshots).
- **Storybook**: A workshop for building, documenting, and testing components in isolation.
- **Test pyramid / testing trophy**: Models for balancing many fast low-level tests with fewer slow high-level ones.
- **Mocking**: Replacing real dependencies with fakes in tests (MSW for network requests).
- **Browser DevTools**: Built-in tools for inspecting elements, debugging JS, and profiling network and performance.
- **Lighthouse**: An automated audit of performance, accessibility, best practices, and SEO.
- **Environment variables**: Configuration values kept outside code, such as API keys, with separate values per environment.
- **Staging environment**: A pre-production copy for final checks.
- **Preview deployment**: A temporary deployment of each branch or pull request for review.
- **Feature flag**: A switch that turns features on or off without redeploying.

## 13. Performance

- **Web performance**: How fast a page loads and responds, which affects conversion, engagement, and search ranking.
- **Core Web Vitals**: Google's three user-centered metrics. "Good" means meeting all three at the 75th percentile of page loads, on mobile and desktop separately:
  - **LCP (Largest Contentful Paint)**: Loading. The time until the largest visible image or text block renders. Good is 2.5 s or less.
  - **INP (Interaction to Next Paint)**: Responsiveness. The latency of user interactions across the visit, reported near the worst case. Good is 200 ms or less. It replaced FID in March 2024.
  - **CLS (Cumulative Layout Shift)**: Visual stability. How much content unexpectedly moves. Good is 0.1 or less.
- **TTFB (Time to First Byte)**: Time until the first byte of the response arrives; a supporting metric for LCP.
- **FCP (First Contentful Paint)**: When any content first appears.
- **TBT (Total Blocking Time)**: Lab metric summing main-thread blocking during load; a proxy for INP.
- **Speed Index**: How quickly the visible page fills in during load (lab).
- **FID (First Input Delay)**: The retired responsiveness metric, replaced by INP.
- **Field data / RUM**: Measurements from real users (real-user monitoring), as in the Chrome UX Report (CrUX).
- **Lab data / synthetic testing**: Measurements in a controlled test (Lighthouse, WebPageTest).
- **Performance budget**: Limits on metrics or file sizes that a team agrees not to exceed.
- **Critical rendering path**: The steps from receiving HTML to painting pixels: DOM, CSSOM, render tree, layout, paint, composite.
- **Render-blocking resource**: CSS or synchronous JS that delays first render.
- **`async` / `defer` / `type="module"`**: Script loading modes that avoid blocking parsing.
- **Resource hints**: `preconnect`, `dns-prefetch`, `preload`, `modulepreload`, and `prefetch`, which help the browser fetch important things early.
- **Fetch priority**: `fetchpriority="high"` tells the browser which resources matter most, such as the LCP image.
- **Speculation Rules API**: Declares which pages the browser may prefetch or prerender for near-instant navigations.
- **bfcache (back/forward cache)**: Keeps whole pages in memory for instant back and forward navigation.
- **Layout thrashing / forced reflow**: Repeatedly reading and writing layout properties in JS, forcing expensive recalculations.
- **Reflow / repaint / composite**: Layout recalculation, redrawing pixels, and layering, from most to least expensive; animating `transform` and `opacity` stays on the compositor.
- **Image optimization**: Right-sizing images, using modern formats (WebP, AVIF), compression, responsive `srcset`, and lazy loading.
- **Image CDN**: A service that resizes and converts images on the fly.
- **Compression**: gzip, Brotli, and Zstandard shrink text responses.
- **Caching**: Storing responses for reuse, controlled by `Cache-Control`, `ETag`, and `Last-Modified` headers.
- **Cache busting / fingerprinting**: Adding content hashes to file names so long-lived caches update when files change.
- **Stale-while-revalidate**: Serving a cached response while fetching a fresh one in the background.
- **Third-party scripts**: Ads, analytics, chat widgets, and tags that often dominate performance costs.
- **Tag manager**: A tool (such as Google Tag Manager) for injecting marketing scripts without code changes.
- **Bundle size / JS cost**: JavaScript is expensive per byte because it must be parsed, compiled, and executed.
- **Yielding to the main thread**: Breaking long tasks up (`scheduler.yield()`, `setTimeout`) so the page stays responsive.
- **Perceived performance**: How fast a site feels, improved with skeletons, optimistic UI, and instant feedback.

## 14. SEO and discoverability

- **SEO (search engine optimization)**: Improving how pages are discovered, understood, and ranked by search engines.
- **Technical SEO**: Crawlability, indexability, site speed, structured data, canonicalization, and similar infrastructure.
- **On-page SEO**: Titles, headings, content, internal links, and media on individual pages.
- **Off-page SEO**: Signals from elsewhere, chiefly backlinks and brand mentions.
- **Crawling / indexing / ranking**: A bot fetches pages, the search engine stores and understands them, then orders them for a query.
- **Googlebot**: Google's crawler, which renders JavaScript but in a delayed second wave, so server-rendered content is safer.
- **Crawl budget**: How many pages a search engine will crawl on a site in a period; mainly a concern for very large sites.
- **robots.txt**: A file telling crawlers which paths they may fetch. It controls crawling, not indexing.
- **Meta robots / X-Robots-Tag**: Page-level directives such as `noindex` and `nofollow`.
- **XML sitemap**: A file listing URLs you want indexed, submitted in search consoles.
- **Canonical URL**: `<link rel="canonical">` names the preferred version among duplicates.
- **Duplicate content**: The same content at several URLs, which splits ranking signals.
- **301 / 302 redirects**: Permanent and temporary redirects. Use 301 (or 308) when moving content permanently.
- **404 / soft 404**: A page-not-found response, and a "not found" page that wrongly returns 200 OK.
- **Title tag**: The `<title>` shown in browser tabs and often as the search result headline.
- **Meta description**: A summary often shown as the search snippet; affects clicks, not ranking.
- **Heading structure**: A clear `<h1>` and logical subheadings help both users and crawlers.
- **Internal linking / anchor text**: Links between your own pages and the clickable words in them, which signal topic and importance.
- **Backlink**: A link from another site. `rel="nofollow"`, `"sponsored"`, and `"ugc"` qualify links.
- **Domain authority**: A third-party estimate of a site's ranking strength (not a Google metric).
- **Keyword research**: Finding the terms people search, with their volume, difficulty, and intent.
- **Search intent**: What the searcher wants: informational, navigational, commercial, or transactional.
- **Long-tail keyword**: A specific, lower-volume query that is often easier to rank for.
- **Topic cluster / pillar page**: A broad hub page linked to detailed subtopic pages.
- **E-E-A-T**: Experience, Expertise, Authoritativeness, and Trustworthiness, concepts from Google's quality rater guidelines.
- **Helpful content**: Google's emphasis on people-first content over pages made mainly to rank.
- **Structured data / schema markup**: Machine-readable descriptions of content using Schema.org vocabulary, usually in JSON-LD, that can enable rich results.
- **Rich results / rich snippets**: Enhanced search listings with stars, prices, FAQs, breadcrumbs, and more.
- **SERP features**: Elements on a search results page beyond plain links: featured snippets, People Also Ask, knowledge panels, image packs, AI Overviews.
- **AI Overviews / generative search**: AI-written summaries at the top of search results, which change click-through patterns *(evolving)*.
- **GEO / AEO** *(evolving)*: Generative engine optimization and answer engine optimization, emerging practices for being cited by AI assistants and AI search.
- **llms.txt** *(evolving)*: A proposed Markdown file at a site's root that points AI tools to its key content; not an official standard.
- **Mobile-first indexing**: Google mainly uses the mobile version of a page for indexing and ranking.
- **Hreflang**: Annotations that tell search engines which language or region version of a page to show.
- **Open Graph / Twitter (X) cards**: Meta tags controlling how links look when shared on social platforms (`og:title`, `og:image`).
- **Favicon**: The small site icon in tabs and search results.
- **Google Search Console / Bing Webmaster Tools**: Free tools for monitoring indexing, queries, and site issues.
- **Web analytics**: Measuring traffic and behavior (Google Analytics 4, Plausible, Fathom, Matomo). Key terms include sessions, users, events, conversions, UTM parameters, and attribution.
- **UTM parameters**: Query-string tags (`utm_source`, `utm_medium`, `utm_campaign`) that track campaign traffic.
- **Local SEO**: Optimizing for location-based searches, including a Google Business Profile and NAP (name, address, phone) consistency.
- **Black-hat SEO**: Manipulative tactics such as keyword stuffing, cloaking, and link schemes that risk penalties.

## 15. Hosting, networking, and deployment

- **Domain name**: A human-readable address like `example.com`, bought from a registrar.
- **TLD (top-level domain)**: The last segment, such as `.com`, `.org`, or `.dev`.
- **Subdomain**: A prefix like `blog.example.com`.
- **Apex / root domain**: The bare domain without a subdomain.
- **DNS (Domain Name System)**: The system that translates domain names to IP addresses.
- **DNS records**: A (IPv4), AAAA (IPv6), CNAME (alias), MX (mail), TXT (verification, SPF), NS (name servers), CAA (allowed certificate authorities).
- **TTL (time to live)**: How long DNS answers are cached.
- **Propagation**: The delay as DNS changes spread through caches.
- **IP address**: The numeric address of a server (IPv4 or IPv6).
- **HTTP / HTTPS**: The web's request–response protocol, and its encrypted version over TLS.
- **HTTP/2 / HTTP/3 (QUIC)**: Newer protocol versions that multiplex requests; HTTP/3 runs over UDP for faster connections.
- **HTTP methods**: GET, POST, PUT, PATCH, DELETE, HEAD, and OPTIONS.
- **Status codes**: 2xx success (200 OK, 204 No Content), 3xx redirects (301, 302, 304 Not Modified), 4xx client errors (400, 401, 403, 404, 429), 5xx server errors (500, 502, 503, 504).
- **Headers**: Metadata on requests and responses, such as `Content-Type`, `Cache-Control`, and `Authorization`.
- **TLS / SSL certificate**: Proves a site's identity and enables encryption. Let's Encrypt issues free certificates automatically.
- **Web server**: Software that serves HTTP, such as Nginx, Apache, and Caddy.
- **Reverse proxy**: A server in front of apps that routes, caches, or terminates TLS.
- **Load balancer**: Spreads traffic across servers.
- **CDN (content delivery network)**: A distributed network of edge servers that cache content near users (Cloudflare, Fastly, Akamai, CloudFront).
- **Edge / PoP**: CDN locations (points of presence) close to users.
- **Origin server**: Where the CDN fetches uncached content from.
- **Cache hit ratio**: The share of requests served from cache.
- **Purge / invalidation**: Clearing cached content after updates.
- **Shared hosting**: Many sites on one server; cheap but limited.
- **VPS (virtual private server)**: A virtual machine with dedicated resources and root access.
- **Dedicated server**: A whole physical machine for one customer.
- **Cloud hosting / IaaS / PaaS**: Renting infrastructure (AWS, Google Cloud, Azure) or a managed platform (Heroku, Render, Fly.io, Railway).
- **Static hosting**: Serving prebuilt files, often with built-in CDN and CI (Netlify, Vercel, Cloudflare Pages, GitHub Pages).
- **Managed WordPress hosting**: Hosts that specialize in running WordPress (WP Engine, Kinsta).
- **Container / Docker**: A packaged app with its dependencies that runs the same everywhere. *Kubernetes* orchestrates many containers.
- **Database**: Relational (PostgreSQL, MySQL, SQLite) or NoSQL (MongoDB, Redis). *Serverless databases* scale automatically (Neon, PlanetScale, Turso, Supabase).
- **ORM**: A library that maps database tables to code objects (Prisma, Drizzle).
- **Object storage**: File storage for media and backups (Amazon S3, Cloudflare R2).
- **Uptime / SLA**: The percentage of time a service is available, and the provider's contractual guarantee.
- **Monitoring / observability**: Tracking errors, logs, metrics, and traces (Sentry, Datadog, OpenTelemetry).
- **Rollback**: Reverting to a previous deployment.
- **Blue-green / canary deployment**: Switching traffic between two environments, or releasing to a small slice of users first.
- **Zero-downtime deploy**: Releasing without taking the site offline.
- **Backup / disaster recovery**: Copies of data and the plan to restore after failure.
- **Email deliverability records**: SPF, DKIM, and DMARC DNS records that authenticate a domain's email.
- **Infrastructure as code (IaC)**: Defining servers and services in config files (Terraform, Pulumi).

## 16. Security and privacy

- **OWASP Top 10**: A widely used list of the most critical web application security risks, such as broken access control, injection, and security misconfiguration.
- **XSS (cross-site scripting)**: Injecting malicious scripts into pages viewed by others. Prevented by escaping output, sanitizing HTML, and using a CSP.
- **CSRF (cross-site request forgery)**: Tricking a logged-in user's browser into sending unwanted requests. Prevented with tokens and `SameSite` cookies.
- **SQL injection**: Inserting database commands through input. Prevented with parameterized queries.
- **Clickjacking**: Hiding a site in an invisible frame to hijack clicks. Prevented with `frame-ancestors` in CSP or `X-Frame-Options`.
- **CSP (Content Security Policy)**: A header that restricts which sources scripts, styles, and other resources may load from.
- **CORS (cross-origin resource sharing)**: Headers that let a server allow specific other origins to read its responses.
- **Same-origin policy**: The browser rule that scripts from one origin can't read data from another by default.
- **Origin**: Scheme, host, and port together, as in `https://example.com:443`.
- **HSTS**: A header forcing browsers to use HTTPS for a domain.
- **Subresource Integrity (SRI)**: A hash on `<script>` or `<link>` tags that ensures third-party files weren't tampered with.
- **Security headers**: CSP, HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, and others.
- **Cookie attributes**: `Secure`, `HttpOnly`, `SameSite` (`Strict`, `Lax`, `None`), `Domain`, `Path`, `Max-Age`.
- **Authentication vs. authorization**: Proving who someone is vs. deciding what they may do.
- **Session**: A server-side record of a logged-in user, linked by a cookie.
- **JWT (JSON Web Token)**: A signed token that carries claims, often used for stateless auth.
- **OAuth 2.0 / OpenID Connect (OIDC)**: Standards for delegated authorization and for signing in with another identity provider ("Sign in with Google").
- **SSO (single sign-on)**: One login across several apps.
- **MFA / 2FA**: Multi-factor authentication, requiring a second proof such as an app code or security key.
- **Passkeys / WebAuthn**: Passwordless sign-in using public-key cryptography stored on devices.
- **Password hashing**: Storing passwords as slow, salted hashes (Argon2, bcrypt), never as plain text.
- **Rate limiting**: Capping requests per client to stop abuse.
- **WAF (web application firewall)**: Filters malicious traffic before it reaches the app.
- **DDoS**: Distributed denial of service, flooding a site with traffic; mitigated by CDNs and WAFs.
- **Bot protection / CAPTCHA**: Telling humans from bots; modern options like Cloudflare Turnstile avoid puzzles.
- **Supply-chain attack**: Compromise through a dependency; mitigated with lockfiles, audits, and pinned versions.
- **Dependency audit**: Scanning packages for known vulnerabilities (`npm audit`, Dependabot).
- **Secrets management**: Keeping API keys and credentials out of code and client bundles.
- **Input validation / output encoding**: Checking data on the server and escaping it for its output context.
- **GDPR**: The EU's data protection regulation, which requires a lawful basis, consent where applicable, and user rights over personal data.
- **CCPA / CPRA**: California's consumer privacy laws.
- **ePrivacy / cookie consent**: EU rules requiring consent for non-essential cookies, usually through a consent banner or a consent management platform (CMP).
- **First-party vs. third-party cookies**: Cookies set by the site you are visiting vs. by other domains; browsers increasingly restrict third-party cookies.
- **PII (personally identifiable information)**: Data that can identify a person.
- **Privacy by design**: Building privacy protections in from the start, such as data minimization.
- **Privacy policy / terms of service**: Legal pages describing data handling and usage rules.
- **PCI DSS**: The security standard for handling payment card data; most sites avoid scope by using hosted payment fields (Stripe, PayPal).

## 17. Content, forms, and internationalization

- **Content strategy**: Planning the creation, delivery, and governance of useful content.
- **UX writing / microcopy**: The short text in interfaces: button labels, error messages, hints, and empty states.
- **Voice and tone**: A brand's consistent personality in writing (voice), adjusted to context (tone).
- **Content-first design**: Designing with real content instead of lorem ipsum, so layouts fit what will actually appear.
- **Lorem ipsum**: Placeholder text; useful early on but it hides content problems.
- **Scannability**: Writing for skimmers with headings, short paragraphs, lists, and front-loaded sentences.
- **Inverted pyramid**: Putting the most important information first.
- **Readability score**: Formulas like Flesch–Kincaid that estimate reading difficulty.
- **Form design best practices**: Single-column layouts, labels above fields, no placeholder-only labels, sensible defaults, clear required and optional markers, and grouped related fields.
- **Placeholder text (forms)**: Example text inside a field; it disappears when typing, so it must never replace a label.
- **Error message**: Should say what went wrong and how to fix it, appear near the field, and be announced to assistive technology.
- **Error summary**: A list of errors at the top of a form linking to each field.
- **Input masking**: Formatting input as the user types (phone numbers, cards); can harm usability if rigid.
- **Checkout flow**: The steps to purchase. Guest checkout, address autocomplete, and fewer fields reduce abandonment.
- **Cart abandonment**: Users leaving before completing a purchase.
- **Internationalization (i18n)**: Building software so it can be adapted to languages and regions without code changes.
- **Localization (l10n)**: Adapting content for a specific locale: translation, formats, imagery, and legal needs.
- **Locale**: A language plus region identifier, such as `en-GB` or `pt-BR`.
- **`lang` attribute**: Declares the page or element language for screen readers, hyphenation, and translation tools.
- **RTL (right-to-left)**: Scripts like Arabic and Hebrew; use `dir="rtl"` and logical CSS properties.
- **Intl API**: Built-in JS formatting for dates, numbers, currencies, lists, plurals, and durations.
- **Unicode / UTF-8**: The universal character set and its dominant encoding.
- **Text expansion**: Translations can be 30% or more longer than English, so layouts need room.
- **Pseudo-localization**: Testing with fake, expanded, accented text to find i18n bugs.

## 18. Using these terms in prompts

Tips for turning this vocabulary into strong prompts for web tasks:

- **Name the standard and level.** Say "meet WCAG 2.2 Level AA" rather than "make it accessible," and list any criteria that matter most (contrast, focus visible, target size).
- **Name the metrics and targets.** Say "LCP under 2.5 s, INP under 200 ms, CLS under 0.1 at the 75th percentile on mobile" rather than "make it fast."
- **Specify the stack.** Framework, rendering mode (SSR, SSG, CSR), styling approach (Tailwind, CSS Modules, vanilla CSS with cascade layers), and hosting target.
- **Specify the browser support target.** For example "Baseline widely available features only," or name browsers and versions.
- **Describe layouts with layout terms.** Grid columns, breakpoints or container queries, spacing scale, type scale, max measure.
- **Ask for states.** Default, hover, focus-visible, active, disabled, loading, empty, error, and success for every interactive component.
- **Give design tokens.** Provide colors, spacing, radii, and type as named tokens so outputs stay consistent.
- **State the audience and user goal.** Personas, jobs to be done, and the primary call to action.
- **Request deliverable formats.** Wireframe description, annotated spec, semantic HTML, component code, test plan, or an audit report with severity ratings.
- **Ask for verification.** For example "run axe and Lighthouse and report failures," or "list which heuristics each issue violates."
- **For visual and UX design work, use the design-quality guide.** [`guides/design-quality.md`](../guides/design-quality.md) has a design-brief template, the generic-AI defaults to forbid, the craft-floor checks and a scored review method; [`integrations/impeccable.md`](../integrations/impeccable.md) maps everyday requests to Impeccable commands.

---

## Sources

Definitions above are paraphrased and synthesized from these references and general professional practice. Consult them for authoritative detail:

**Standards bodies and specifications**
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*: https://www.w3.org/TR/WCAG22/
- W3C WAI, *What's New in WCAG 2.2*: https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- W3C WAI, *WCAG 3 Introduction*: https://www.w3.org/WAI/WCAG3
- W3C, *W3C Accessibility Guidelines (WCAG) 3.0* Working Draft: https://www.w3.org/TR/wcag-3.0/
- W3C WAI, *ARIA Authoring Practices Guide*: https://www.w3.org/WAI/ARIA/apg/
- WHATWG, *HTML Living Standard*: https://html.spec.whatwg.org/
- W3C CSS Working Group, *CSS specifications index*: https://www.w3.org/Style/CSS/
- W3C Design Tokens Community Group: https://www.designtokens.org/
- Ecma TC39, *ECMAScript proposals*: https://github.com/tc39/proposals

**Developer documentation**
- MDN Web Docs (HTML, CSS, JavaScript, Web APIs, Glossary): https://developer.mozilla.org/
- web.dev, *Web Vitals*: https://web.dev/vitals/
- web.dev, *Baseline* and *Baseline 2025*: https://web.dev/baseline/ and https://web.dev/baseline/2025
- web.dev, *A definition update for Baseline*: https://web.dev/blog/baseline-definition-update
- web.dev, *Interop 2025*: https://web.dev/blog/interop-2025
- HTTP Archive, *Web Almanac 2025: Performance*: https://almanac.httparchive.org/en/2025/performance
- Can I use: https://caniuse.com/

**UX and design**
- Nielsen Norman Group, articles and glossary (usability heuristics, research methods, IA): https://www.nngroup.com/
- Laws of UX (Hick, Fitts, Jakob, Miller): https://lawsofux.com/
- Brad Frost, *Atomic Design*: https://atomicdesign.bradfrost.com/
- Google, *Material Design 3*: https://m3.material.io/
- Apple, *Human Interface Guidelines*: https://developer.apple.com/design/human-interface-guidelines/
- GOV.UK Design System (forms, error messages, plain language): https://design-system.service.gov.uk/

**SEO, security, and privacy**
- Google Search Central documentation: https://developers.google.com/search/docs
- Schema.org vocabulary: https://schema.org/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- European Commission, *European Accessibility Act*: https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en

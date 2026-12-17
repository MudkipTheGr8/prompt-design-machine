# Civil Engineering Glossary

A working dictionary of civil engineering terminology for writing precise prompts. Definitions are original, concise paraphrases written for this project (not copied from any published dictionary). Terms are grouped by subfield, mostly alphabetical within each group. Canadian usage (NBCC, CSA, limit states design, SI units) is the default; common US equivalents are noted where they differ.

- **Last updated:** 2026-12-17
- **Scope:** general practice, structural, seismic, geotechnical, hydraulic and water resources, environmental, transportation, surveying, materials, construction and project delivery, and Canadian codes and standards.

> **Code editions (check before relying on them).** The 2025 National Building Code of Canada (NBCC 2025) was released by the Canadian Board for Harmonized Construction Codes in early 2026; most provinces still enforce a code based on NBCC 2020 until they adopt the new edition. Current CSA design standards as of this writing include A23.3:24 (concrete), S16:24 (steel) and S6:25 (Canadian Highway Bridge Design Code). Always name the edition in a prompt.

## Contents

1. [General practice and design philosophy](#1-general-practice-and-design-philosophy)
2. [Structural analysis and mechanics](#2-structural-analysis-and-mechanics)
3. [Reinforced and prestressed concrete](#3-reinforced-and-prestressed-concrete)
4. [Structural steel](#4-structural-steel)
5. [Timber and masonry](#5-timber-and-masonry)
6. [Bridges](#6-bridges)
7. [Earthquake engineering](#7-earthquake-engineering)
8. [Wind, snow and other loads](#8-wind-snow-and-other-loads)
9. [Geotechnical: soil properties and classification](#9-geotechnical-soil-properties-and-classification)
10. [Geotechnical: site investigation and testing](#10-geotechnical-site-investigation-and-testing)
11. [Geotechnical: foundations](#11-geotechnical-foundations)
12. [Geotechnical: slopes, retaining structures and ground improvement](#12-geotechnical-slopes-retaining-structures-and-ground-improvement)
13. [Hydrology](#13-hydrology)
14. [Hydraulics and open-channel flow](#14-hydraulics-and-open-channel-flow)
15. [Stormwater, water supply and wastewater](#15-stormwater-water-supply-and-wastewater)
16. [Dams, coastal and river engineering](#16-dams-coastal-and-river-engineering)
17. [Transportation: geometric design](#17-transportation-geometric-design)
18. [Transportation: traffic engineering](#18-transportation-traffic-engineering)
19. [Pavements and road materials](#19-pavements-and-road-materials)
20. [Construction materials and testing](#20-construction-materials-and-testing)
21. [Surveying and geomatics](#21-surveying-and-geomatics)
22. [Construction methods and site works](#22-construction-methods-and-site-works)
23. [Project delivery, contracts and management](#23-project-delivery-contracts-and-management)
24. [Canadian codes, standards and regulatory terms](#24-canadian-codes-standards-and-regulatory-terms)
25. [Abbreviations](#25-abbreviations)
26. [Sources and further reading](#26-sources-and-further-reading)

---

## 1. General practice and design philosophy

- **Allowable stress design (ASD / working stress design)** — Older method that keeps service-level stresses below a fraction of material strength using a single global factor of safety. Largely replaced in Canada by limit states design.
- **As-built drawings (record drawings)** — Drawings revised after construction to show what was actually built, including field changes.
- **Constructability** — How easily and economically a design can be built with available methods, equipment and labour.
- **Datum** — Reference surface or point from which elevations or coordinates are measured.
- **Design basis memorandum (DBM / basis of design)** — Document recording the criteria, codes, loads, assumptions and performance targets a design must meet.
- **Design life (service life)** — Period over which a structure is intended to perform with only planned maintenance; e.g., 50 years for typical buildings and 75 years for bridges under CSA S6.
- **Ductility** — Ability of a member or system to deform well past yield without losing strength, giving warning before failure.
- **Engineer of record (EOR)** — Licensed engineer who takes professional responsibility for a design and seals the drawings.
- **Factor of safety (FS)** — Ratio of capacity to demand; used directly in ASD and in geotechnical stability checks.
- **Importance category / importance factor** — Classification of a building by consequence of failure (Low, Normal, High, Post-disaster in NBCC) that scales the design loads.
- **Limit states design (LSD; LRFD in the US)** — Design method that checks that factored resistance is at least equal to the effect of factored loads for every relevant limit state.
- **Load combination** — Specified set of factored loads assumed to act together, e.g., 1.25D + 1.5L + 1.0S in NBCC.
- **Load factor (α)** — Multiplier on a specified load that accounts for its variability and the chance of being exceeded.
- **Peer review** — Independent check of a design by a qualified engineer not involved in producing it.
- **Redundancy** — Availability of alternative load paths so that failure of one member does not cause collapse.
- **Resistance factor (φ)** — Multiplier, less than 1, applied to nominal resistance to account for material variability, workmanship and consequences of failure (e.g., φc = 0.65 for concrete, φs = 0.85 for reinforcing steel in CSA A23.3).
- **Robustness** — Ability of a structure to withstand accidental events or local damage without disproportionate collapse.
- **Serviceability limit state (SLS)** — Condition that affects use or appearance rather than safety: excessive deflection, vibration, cracking or drift.
- **Specified load** — Load value given by the code or determined for the site before any load factor is applied (the "unfactored" or "service" load).
- **Stamp / seal** — Mark of a licensed Professional Engineer (P.Eng.) certifying responsibility for a document.
- **Tributary area** — Area of floor, roof or wall whose load is assumed to flow to a given member.
- **Ultimate limit state (ULS)** — Condition involving collapse or safety: loss of strength, stability, overturning, sliding, rupture or fatigue fracture.
- **Value engineering** — Structured review that looks for lower-cost ways to provide the same function and quality.

## 2. Structural analysis and mechanics

- **Axial force** — Internal force acting along the longitudinal axis of a member, either tension or compression.
- **Bending moment** — Internal moment causing a member to flex; positive moment usually puts the bottom fibre in tension.
- **Buckling** — Sudden lateral instability of a compression member or plate at a load below its material strength.
- **Cantilever** — Member fixed at one end and free at the other.
- **Centroid** — Geometric centre of a cross-section; the neutral axis passes through it in elastic bending.
- **Continuous beam** — Beam spanning over more than two supports without hinges, producing negative moments over interior supports.
- **Creep** — Time-dependent increase in strain under sustained stress, significant in concrete and timber.
- **Dead load (D)** — Permanent weight of the structure and fixed elements such as finishes, partitions and services.
- **Deflection** — Displacement of a point on a member under load; often limited to span/360 for live load on floors.
- **Degree of indeterminacy** — Number of unknown reactions or internal forces beyond those solvable by statics alone.
- **Diaphragm** — Horizontal or sloped element (floor or roof) that carries lateral loads to the vertical lateral-force-resisting system.
- **Effective length (KL)** — Length of an equivalent pin-ended column with the same buckling load; K reflects end restraint.
- **Euler buckling load** — Theoretical elastic buckling load of an ideal pin-ended column: π²EI/L².
- **Finite element method (FEM / FEA)** — Numerical analysis that divides a structure into small elements to solve for displacements, stresses and strains.
- **Fixed support** — Support that prevents translation and rotation and develops a moment reaction.
- **Influence line** — Graph of how a reaction, shear or moment at one point varies as a unit load moves across the structure; used for moving loads.
- **Lateral-torsional buckling (LTB)** — Combined sideways deflection and twisting of an unbraced beam's compression flange.
- **Live load (L)** — Variable load from use and occupancy, such as people, furniture and stored goods.
- **Load path** — Route by which loads travel through members and connections to the foundation.
- **Modulus of elasticity (Young's modulus, E)** — Slope of the elastic part of the stress-strain curve; about 200 000 MPa for steel.
- **Moment of inertia (second moment of area, I)** — Section property measuring resistance to bending.
- **Moment distribution** — Iterative hand method (Hardy Cross) for analysing indeterminate beams and frames.
- **Moment frame** — Frame that resists lateral loads through bending of beams and columns with rigid connections.
- **P-delta effect** — Additional moments caused by vertical loads acting on a laterally displaced structure; a second-order effect.
- **Pin (hinge) support** — Support that prevents translation but allows rotation.
- **Plastic hinge** — Zone of a ductile member that has yielded through its depth and rotates at roughly constant moment.
- **Plastic section modulus (Z)** — Section property used to compute full plastic moment: Mp = Fy·Z.
- **Poisson's ratio (ν)** — Ratio of lateral strain to axial strain under uniaxial load.
- **Radius of gyration (r)** — √(I/A); used to express column slenderness as KL/r.
- **Roller support** — Support that resists force in one direction only and allows rotation and translation along its surface.
- **Second-order analysis** — Analysis that includes the effect of deformed geometry on internal forces.
- **Section modulus (elastic, S)** — I divided by the distance to the extreme fibre; relates moment to extreme-fibre stress.
- **Shear force** — Internal force acting perpendicular to a member's axis.
- **Shear wall** — Vertical wall designed to resist in-plane lateral forces.
- **Simply supported** — Span supported by a pin at one end and a roller at the other, with zero end moments.
- **Slenderness ratio** — KL/r; higher values mean greater susceptibility to buckling.
- **Statically determinate** — Structure whose reactions and internal forces can be found from equilibrium alone.
- **Stiffness method (direct stiffness / matrix method)** — Matrix approach that assembles member stiffnesses to solve for joint displacements; the basis of most structural software.
- **Strain** — Change in length divided by original length (dimensionless).
- **Stress** — Internal force per unit area (MPa = N/mm²).
- **Torsion** — Twisting of a member about its longitudinal axis.
- **Truss** — Triangulated framework whose members carry primarily axial forces.
- **Vibration (floor)** — Serviceability concern where walking or machinery excites perceptible motion; checked by natural frequency and acceleration criteria.
- **Yield strength (Fy)** — Stress at which a material begins to deform permanently.

## 3. Reinforced and prestressed concrete

- **Balanced condition** — Strain state in which tension steel yields at the same moment the concrete reaches its crushing strain.
- **Bar designation** — Canadian metric rebar sizes: 10M, 15M, 20M, 25M, 30M, 35M, 45M, 55M (nominal diameter in mm).
- **Bonded tendon** — Prestressing tendon grouted inside a duct so it bonds to the surrounding concrete.
- **Clear cover** — Distance from the concrete surface to the nearest reinforcement, set for durability and fire resistance.
- **Column interaction diagram** — Plot of combined axial load and moment capacity for a column section.
- **Compressive strength (f′c)** — Specified 28-day cylinder strength of concrete, in MPa.
- **Cracked section** — Section analysed assuming concrete in tension carries no stress.
- **Development length (ld)** — Embedded length a bar needs to develop its yield strength through bond.
- **Drop panel** — Local thickening of a flat slab around a column to increase punching shear and negative moment capacity.
- **Effective depth (d)** — Distance from the extreme compression fibre to the centroid of tension reinforcement.
- **Equivalent rectangular stress block** — Simplified compression stress distribution used in flexural design (α1, β1 in CSA A23.3).
- **Exposure class** — CSA A23.1 category (C, F, N, A, S) describing chlorides, freeze-thaw, sulphate or other severity; sets minimum strength, air content and w/cm ratio.
- **Flat plate / flat slab** — Two-way slab supported directly on columns without beams; a flat slab has drop panels or capitals.
- **Hook** — Standard bend at the end of a bar used to anchor it where straight development length is unavailable.
- **Lap splice** — Overlap of two bars to transfer force between them.
- **Modified compression field theory (MCFT)** — Shear model underlying the general method of shear design in CSA A23.3 and CSA S6.
- **Moment redistribution** — Allowed adjustment of elastic moments in continuous members, relying on ductility.
- **One-way slab** — Slab that spans primarily in one direction (aspect ratio over about 2).
- **Post-tensioning (PT)** — Prestressing in which tendons are tensioned after the concrete hardens.
- **Prestress losses** — Reduction in tendon force from elastic shortening, creep, shrinkage, relaxation, friction and anchor set.
- **Pretensioning** — Prestressing in which strands are tensioned before concrete is cast, typically in a precast plant.
- **Punching shear (two-way shear)** — Failure in which a column punches through a slab along a truncated cone; checked on a critical section around the column.
- **Reinforcement ratio (ρ)** — Area of steel divided by effective cross-sectional area.
- **Shrinkage and temperature reinforcement** — Minimum steel to control cracking from drying shrinkage and thermal movement.
- **Stirrup** — Transverse reinforcement around longitudinal bars that resists shear and confines concrete.
- **Strut-and-tie model (STM)** — Truss analogy used to design disturbed regions (D-regions) such as corbels, deep beams and pile caps.
- **Tie (column tie)** — Lateral reinforcement in a column that restrains longitudinal bars against buckling.
- **Transfer length** — Length over which a pretensioned strand transfers its force to concrete.
- **Two-way slab** — Slab that carries load in two directions to supports on all sides.
- **Water-cementing materials ratio (w/cm)** — Mass of water divided by mass of cement plus supplementary cementing materials; governs strength and durability.

## 4. Structural steel

- **Base plate** — Plate welded to a column bottom that spreads load to the foundation through anchor rods.
- **Bearing-type connection** — Bolted joint that transfers shear by bolt bearing against the plates.
- **Bolt grades** — Common high-strength bolts are ASTM F3125 Grade A325 and A490.
- **Braced frame** — Frame that resists lateral load through diagonal members acting in axial tension and compression (concentrically or eccentrically braced).
- **Built-up member** — Member fabricated from plates or shapes joined by welds or bolts.
- **Class of section (1 to 4)** — CSA S16 classification by width-to-thickness ratios: Class 1 (plastic design), 2 (compact), 3 (non-compact), 4 (slender).
- **Composite beam** — Steel beam connected to a concrete slab by shear connectors so they act together.
- **Coping** — Removing part of a flange to fit one member against another.
- **Fillet weld** — Triangular weld joining two surfaces at an angle; size given by leg length.
- **Gusset plate** — Plate connecting members at a truss or brace joint.
- **HSS (hollow structural section)** — Rectangular, square or round tube; Canadian HSS is typically CSA G40.21 350W Class C or H.
- **Moment connection** — Connection that transfers moment as well as shear between beam and column.
- **Net section** — Cross-section remaining after bolt holes are deducted; governs tension rupture.
- **Open-web steel joist (OWSJ)** — Lightweight shop-fabricated truss used to support floors and roofs.
- **Partial joint penetration (PJP) / complete joint penetration (CJP) weld** — Groove welds that fuse part or all of the joint thickness.
- **Shear connector (shear stud)** — Headed stud welded to a beam flange to make a composite beam.
- **Shear lag** — Uneven stress distribution when only part of a member's section is connected; reduces effective net area.
- **Slip-critical connection** — Pretensioned bolted joint that transfers load by friction between faying surfaces.
- **Stiffener** — Plate welded to a web or flange to prevent local buckling or crippling.
- **Web crippling** — Local failure of a thin web under a concentrated load.
- **Weld electrode (E49XX)** — Filler metal; E49XX has a tensile strength of 490 MPa (the Canadian equivalent of E70XX).
- **W-shape** — Wide-flange I-section; designated by nominal depth (mm) and mass (kg/m), e.g., W310×39.

## 5. Timber and masonry

### Timber

- **CLT (cross-laminated timber)** — Panel of lumber layers glued at right angles; used for floors and walls in mass timber buildings.
- **Duration of load factor (KD)** — CSA O86 factor that adjusts timber strength for how long a load acts.
- **EMTC (encapsulated mass timber construction)** — Construction type in the NBCC allowing taller mass timber buildings with timber encapsulated for fire protection.
- **Glulam (glued-laminated timber)** — Engineered member made of laminations glued with parallel grain.
- **Grade (lumber)** — Strength classification such as Select Structural, No. 1, No. 2 for visually graded lumber, or MSR for machine-stress-rated lumber.
- **LVL / PSL / LSL** — Structural composite lumber: laminated veneer, parallel strand and laminated strand lumber.
- **OSB (oriented strand board)** — Panel made of oriented wood strands, common for wall and roof sheathing.
- **Part 9 construction** — Small buildings (three storeys or less, up to 600 m² footprint, certain occupancies) designed to the prescriptive rules of NBCC Part 9.
- **Platform framing** — Light wood framing in which each floor provides a platform for the walls of the next storey.
- **Service condition factor (KS)** — CSA O86 factor reducing strength for wet service.
- **Species group** — Grouping of wood species with similar properties, e.g., S-P-F (spruce-pine-fir), D.Fir-L, Hem-Fir.

### Masonry

- **Bond beam** — Horizontal course of reinforced, grouted masonry units acting as a beam.
- **CMU (concrete masonry unit)** — Concrete block; common actual widths in Canada are 140, 190, 240 and 290 mm (190 mm is standard).
- **Grout** — Fluid mix used to fill masonry cores and bond reinforcement.
- **Mortar type** — Classification by strength and composition (Type S, N in CSA A179).
- **Partially / fully grouted** — Masonry in which only reinforced cores, or all cores, are filled with grout.
- **Veneer** — Non-load-bearing masonry facing tied to a backup wall.
- **Wall tie** — Metal connector anchoring veneer to backup structure.

## 6. Bridges

- **Abutment** — End support of a bridge that also retains the approach fill.
- **Approach slab** — Reinforced slab at each end of a bridge that bridges settlement of the approach fill.
- **Bearing** — Device that transfers loads from superstructure to substructure while allowing specified movement or rotation (elastomeric, pot, disc, sliding).
- **CL-625 truck** — Design truck in CSA S6 with a total load of 625 kN; provinces may use variants such as CL-625-ONT or CL-800 in some cases.
- **Deck** — Riding surface and its supporting slab.
- **Dynamic load allowance (DLA)** — Increase applied to static truck loads to account for impact and vibration.
- **Expansion joint** — Gap in the deck that allows thermal and other movements.
- **Girder** — Main longitudinal beam supporting the deck.
- **Integral abutment bridge** — Bridge without bearings or expansion joints at abutments; superstructure is cast monolithically with the abutments.
- **Lane load** — Uniformly distributed load used with or instead of truck loads to represent traffic.
- **Pier** — Intermediate support between abutments.
- **Scour** — Erosion of streambed material around piers and abutments by flowing water.
- **Span** — Distance between supports.
- **Substructure / superstructure** — Parts below the bearings (piers, abutments, foundations) and above (deck, girders).
- **Wingwall** — Retaining wall extending from an abutment to hold the embankment slopes.
- **Bridge types** — Beam/girder, box girder, truss, arch, cable-stayed, suspension, culvert.

## 7. Earthquake engineering

- **Base shear (V)** — Total lateral seismic force at the base of a structure.
- **Capacity design** — Design approach that chooses ductile yielding mechanisms and makes all other elements strong enough to remain elastic.
- **Ductility-related force modification factor (Rd)** — NBCC factor reflecting the ductility of the seismic force resisting system.
- **Equivalent static force procedure (ESFP)** — Simplified NBCC method that applies a distribution of lateral forces in place of dynamic analysis, allowed for regular or low-hazard structures.
- **Fundamental period (Ta)** — Period of the first mode of vibration.
- **Higher mode factor (Mv)** — NBCC factor that adjusts base shear for higher-mode effects.
- **Inter-storey drift** — Relative lateral displacement between adjacent floors, limited to protect structure and non-structural elements.
- **Irregularity** — Feature of a structure (soft storey, torsional, mass, geometric) that changes its seismic behaviour and design requirements.
- **Liquefaction** — Loss of strength in saturated loose granular soil when earthquake shaking raises pore pressure.
- **Modal response spectrum analysis** — Dynamic analysis combining responses of individual vibration modes using a design spectrum.
- **Non-linear time history analysis (NLTHA)** — Analysis that runs ground motion records through a non-linear model.
- **Overstrength-related force modification factor (Ro)** — NBCC factor accounting for reserve strength beyond design.
- **Peak ground acceleration (PGA)** — Maximum ground acceleration at a site for a given probability of exceedance.
- **Seismic force resisting system (SFRS)** — Elements designed to resist earthquake forces (e.g., ductile moment frames, braced frames, shear walls).
- **Site class** — Classification of site stiffness; NBCC 2020 and 2025 use Vs30 (average shear wave velocity over the top 30 m) to define site designations as well as Classes A to F.
- **Spectral acceleration Sa(T)** — Peak acceleration response of a single-degree-of-freedom oscillator with period T; NBCC gives values for a 2% in 50-year probability.
- **Smax** — Parameter introduced for Part 9 seismic provisions in NBCC 2025, replacing the use of Sa(0.2).
- **Uniform hazard spectrum (UHS)** — Spectrum in which every period has the same probability of exceedance.
- **Base isolation** — System that decouples a structure from ground motion using flexible bearings.
- **Damper** — Device (viscous, friction, tuned mass) that dissipates energy to reduce response.

## 8. Wind, snow and other loads

- **Climatic data (NBCC Appendix C)** — Table of design values by location: snow load, rain load, hourly wind pressures, design temperatures. NBCC 2025 adds projections reflecting climate change.
- **Drift (snow)** — Accumulation of snow against a higher roof or parapet, producing a local load increase.
- **Exposure factor (Ce)** — NBCC factor that adjusts wind pressure for height and terrain roughness.
- **Gust effect factor (Cg)** — Factor accounting for dynamic gust effects in wind pressure.
- **Hourly wind pressure (q)** — Reference velocity pressure for a site, with a 1-in-50-year return period.
- **Internal pressure coefficient (Cpi)** — Factor for wind pressure inside a building, depending on openings.
- **Ground snow load (Ss) / associated rain load (Sr)** — Climatic snow and rain values used to calculate roof snow load.
- **Roof snow load (S)** — S = Is[Ss(Cb·Cw·Cs·Ca) + Sr]; includes basic, wind, slope and accumulation factors.
- **Thermal load (T)** — Effects of temperature change, shrinkage and creep.
- **Earth pressure (H)** — Lateral load from retained soil or groundwater.
- **Wind tunnel testing** — Model testing used where code methods are inadequate, such as for tall or unusual buildings.

## 9. Geotechnical: soil properties and classification

- **Atterberg limits** — Water contents marking transitions between soil states: liquid limit (LL), plastic limit (PL) and shrinkage limit (SL).
- **Bulk (total) unit weight (γ)** — Weight of soil, including water, per unit volume (kN/m³).
- **Clay / silt / sand / gravel** — Soil fractions by particle size; the boundaries depend on the system (USCS uses 0.075 mm between fines and sand and 4.75 mm between sand and gravel).
- **Coefficient of consolidation (cv)** — Parameter governing the rate of primary consolidation.
- **Cohesion (c, c′)** — Shear strength intercept of the failure envelope; c′ is the effective-stress value.
- **Compression index (Cc) / recompression index (Cr)** — Slopes of the void ratio vs. log effective stress curve on virgin and reload branches.
- **Consolidation** — Gradual volume decrease of saturated fine soil as pore water drains under load.
- **Dilatancy** — Volume increase of dense granular soil when sheared.
- **Drained / undrained conditions** — Loading slow enough for excess pore pressure to dissipate, or fast enough that it cannot (typical short-term behaviour of clays).
- **Effective stress (σ′)** — Total stress minus pore water pressure; controls soil strength and deformation (Terzaghi's principle).
- **Friction angle (φ′)** — Angle of shearing resistance in the Mohr-Coulomb envelope.
- **Grain size distribution (gradation)** — Proportion of particles by size, from sieve and hydrometer tests; described as well graded, poorly graded or gap graded.
- **Hydraulic conductivity (permeability, k)** — Rate at which water flows through soil under a unit hydraulic gradient (m/s).
- **Leda clay (Champlain Sea clay)** — Sensitive marine clay of the Ottawa and St. Lawrence valleys, prone to retrogressive landslides.
- **Mohr-Coulomb failure criterion** — τ = c′ + σ′·tan φ′; the most common soil shear strength model.
- **Muskeg** — Canadian term for organic peat terrain with very high compressibility and low strength.
- **Overconsolidation ratio (OCR)** — Ratio of preconsolidation pressure to current effective stress.
- **Permafrost** — Ground that stays at or below 0 °C for at least two consecutive years; its active layer thaws seasonally.
- **Plasticity index (PI)** — LL minus PL; the moisture range over which soil behaves plastically.
- **Pore water pressure (u)** — Pressure of water in the soil voids.
- **Preconsolidation pressure (σ′p)** — Highest effective stress a soil has previously experienced.
- **Relative density (Dr)** — Measure of how dense a granular soil is relative to its loosest and densest states.
- **Secondary compression** — Creep settlement continuing after primary consolidation ends.
- **Sensitivity (St)** — Ratio of undisturbed to remoulded undrained strength in clay.
- **Specific gravity (Gs)** — Density of soil solids relative to water, about 2.65 to 2.75 for most minerals.
- **Swelling (expansive) soil** — Clay that increases in volume when wetted, usually high-plasticity smectite.
- **Till** — Unsorted glacial deposit of mixed particle sizes, common across Canada.
- **Undrained shear strength (su, cu)** — Shear strength of saturated clay under undrained loading.
- **Unified Soil Classification System (USCS)** — Classification using group symbols such as GW, SP, ML, CL, CH, OH and Pt.
- **Void ratio (e) / porosity (n)** — Volume of voids divided by volume of solids, or by total volume.
- **Water (moisture) content (w)** — Mass of water divided by mass of dry solids.

## 10. Geotechnical: site investigation and testing

- **Borehole log** — Record of soil and rock layers, samples, tests and groundwater found in a borehole.
- **Cone penetration test (CPT / CPTu)** — In-situ test pushing an instrumented cone to measure tip resistance, sleeve friction and (CPTu) pore pressure.
- **Consolidated undrained (CU) / unconsolidated undrained (UU) / consolidated drained (CD) triaxial test** — Laboratory shear tests under controlled drainage conditions.
- **Direct shear test** — Laboratory test shearing a sample along a fixed plane.
- **Field vane test** — In-situ test rotating a vane in clay to measure undrained strength.
- **Geotechnical baseline report (GBR)** — Contract document stating the ground conditions bidders should assume, used to allocate risk.
- **Geotechnical investigation report** — Report presenting site conditions and design recommendations (bearing, settlement, lateral pressures, excavations).
- **Oedometer test** — One-dimensional consolidation test giving compressibility and consolidation parameters.
- **Piezometer** — Instrument measuring groundwater pressure at a specific depth.
- **Proctor test (standard / modified)** — Laboratory compaction test giving maximum dry density and optimum moisture content.
- **Rock quality designation (RQD)** — Percentage of a rock core run made of intact pieces 100 mm or longer.
- **Shelby tube** — Thin-walled sampler for relatively undisturbed cohesive samples.
- **Split-spoon sampler** — Thick-walled sampler driven in the SPT, giving disturbed samples.
- **Standard penetration test (SPT, N-value)** — Count of hammer blows needed to drive a split-spoon sampler 300 mm; N60 is normalized to 60% hammer energy.
- **Test pit** — Excavation that lets engineers inspect and sample near-surface soils directly.

## 11. Geotechnical: foundations

- **Allowable bearing pressure** — Pressure a footing can apply without exceeding settlement limits or a safety margin against shear failure.
- **Bearing capacity (ultimate / factored)** — Pressure causing shear failure of soil beneath a foundation; factored geotechnical resistance at ULS uses a geotechnical resistance factor.
- **Caisson (drilled shaft, bored pile)** — Large-diameter cast-in-place deep foundation.
- **Deep foundation** — Piles or shafts that carry load to deeper, stronger strata.
- **Differential settlement** — Difference in settlement between parts of a structure, which causes distortion and cracking.
- **Downdrag (negative skin friction)** — Downward drag on a pile from soil settling relative to it.
- **End bearing** — Pile resistance developed at the tip.
- **Footing (spread / strip / combined)** — Shallow foundation spreading column or wall loads over soil.
- **Frost depth** — Depth of seasonal frost penetration; footings in Canada are placed below it (often 1.2 m to over 2 m).
- **Frost heave** — Upward ground movement from ice lens growth in frost-susceptible soils.
- **Geotechnical resistance factor (Φgu, Φgs)** — Resistance factors for ULS and SLS geotechnical resistance in NBCC and CSA S6.
- **Helical pile** — Steel shaft with helical plates screwed into the ground.
- **Mat (raft) foundation** — Single thick slab supporting a whole structure.
- **Pile cap** — Concrete block transferring column load to a pile group.
- **Pile driving formula / dynamic testing (PDA)** — Methods to estimate pile capacity from driving behaviour; the Pile Driving Analyzer measures strain and acceleration.
- **Pile load test (static)** — Test applying load to a pile and measuring settlement to confirm capacity.
- **Shaft (skin) friction** — Resistance developed along the sides of a pile.
- **Shallow foundation** — Foundation bearing near the surface, with embedment depth typically less than its width.
- **Subgrade modulus (modulus of subgrade reaction, ks)** — Spring stiffness of soil used in beam-on-elastic-foundation analysis.

## 12. Geotechnical: slopes, retaining structures and ground improvement

- **Active / at-rest / passive earth pressure (Ka, K0, Kp)** — Lateral pressure coefficients for a wall moving away from soil, not moving, or pushed into soil.
- **Anchor (ground anchor / tieback)** — Tensioned tendon grouted in soil or rock to restrain a wall.
- **Cantilever retaining wall** — Reinforced concrete wall resisting earth pressure by bending of the stem and the weight of soil on the heel.
- **Cofferdam** — Temporary enclosure that keeps water out of an excavation.
- **Dewatering** — Lowering groundwater by pumping (sumps, wellpoints, deep wells) to allow dry excavation.
- **Dynamic compaction** — Densifying loose soil by repeatedly dropping a heavy weight.
- **Gabion** — Wire basket filled with rock, used for walls and erosion protection.
- **Geosynthetics** — Polymer products used in soil: geotextile (separation, filtration), geogrid (reinforcement), geomembrane (barrier), geocomposite (drainage).
- **Grouting (permeation, compaction, jet)** — Injecting material into ground to strengthen it or cut off water.
- **Limit equilibrium methods** — Slope stability analyses (Bishop, Janbu, Spencer, Morgenstern-Price) that compare resisting to driving forces along trial slip surfaces.
- **Mechanically stabilized earth (MSE) wall** — Compacted fill reinforced with layers of strips or geogrids, with a facing.
- **Preloading / surcharging** — Placing temporary fill to consolidate soft soil before construction, often with wick drains.
- **Retrogressive landslide** — Slide that progresses backwards into the slope, typical of sensitive clays.
- **Secant / tangent pile wall** — Wall of overlapping or touching bored piles.
- **Sheet pile wall** — Interlocking steel sheets driven to form a wall.
- **Shoring** — Temporary support of excavation sides or of a structure.
- **Soil nailing** — Reinforcing a cut slope with grouted bars and a shotcrete facing.
- **Stone columns** — Columns of compacted gravel that strengthen and drain soft soil.
- **Wick drains (prefabricated vertical drains, PVD)** — Band drains installed vertically to speed consolidation.

## 13. Hydrology

- **Annual exceedance probability (AEP)** — Probability that a flow or rainfall is equalled or exceeded in any year; a 1% AEP event is the "100-year" event.
- **Baseflow** — Portion of streamflow fed by groundwater.
- **Catchment (watershed, drainage basin)** — Area draining to a given point.
- **Curve number (CN)** — SCS/NRCS parameter estimating runoff from land use and soil group.
- **Design storm** — Rainfall event of a chosen duration and return period used for design (e.g., Chicago, SCS Type II, AES distributions).
- **Evapotranspiration** — Combined water loss from evaporation and plant transpiration.
- **Hydrograph** — Plot of flow versus time at a point.
- **IDF curve (intensity-duration-frequency)** — Relationship of rainfall intensity to duration for various return periods; in Canada, published by Environment and Climate Change Canada.
- **Infiltration** — Movement of water into the soil surface.
- **Peak flow** — Maximum discharge during an event.
- **Rational method** — Q = CiA/360 (Q in m³/s, i in mm/h, A in ha); estimates peak flow from small catchments.
- **Regional flood** — Ontario term for the flood standard (e.g., Hurricane Hazel or Timmins storm) used for floodplain regulation.
- **Return period** — Average recurrence interval, the inverse of AEP.
- **Runoff coefficient (C)** — Fraction of rainfall that becomes runoff in the rational method.
- **Time of concentration (tc)** — Time for runoff to travel from the hydraulically most distant point to the outlet.
- **Unit hydrograph** — Runoff hydrograph from one unit of excess rainfall over a given duration.

## 14. Hydraulics and open-channel flow

- **Bernoulli equation** — Energy conservation along a streamline: pressure head + velocity head + elevation head = constant (ignoring losses).
- **Critical depth / critical flow** — Depth at which specific energy is minimum and the Froude number equals 1.
- **Culvert** — Conduit carrying a watercourse under a road or embankment; flow is controlled at the inlet or the outlet.
- **Darcy-Weisbach equation** — Head loss in pipes: hf = f(L/D)(V²/2g).
- **Energy grade line (EGL) / hydraulic grade line (HGL)** — Lines showing total head and piezometric head along a flow path.
- **Froude number (Fr)** — Ratio of inertial to gravity forces in open-channel flow; Fr < 1 subcritical, > 1 supercritical.
- **Hazen-Williams equation** — Empirical pipe flow formula using a roughness coefficient C; common in water distribution design.
- **Hydraulic jump** — Abrupt transition from supercritical to subcritical flow, dissipating energy.
- **Hydraulic radius (R)** — Flow area divided by wetted perimeter.
- **Manning's equation** — V = (1/n)R^(2/3)S^(1/2) in SI; n is the roughness coefficient.
- **Minor losses** — Head losses at fittings, bends, entrances and exits (K·V²/2g).
- **Normal depth** — Depth of uniform flow for a given discharge, slope and roughness.
- **Reynolds number (Re)** — Ratio of inertial to viscous forces; indicates laminar or turbulent flow.
- **Specific energy** — Depth plus velocity head, measured from the channel bed.
- **Water hammer (surge)** — Pressure wave from a sudden change in pipe flow velocity.
- **Weir / orifice** — Structures for measuring or controlling flow over a crest or through an opening.
- **HEC-RAS** — US Army Corps of Engineers software for river hydraulics and floodplain modelling.

## 15. Stormwater, water supply and wastewater

### Stormwater

- **Bioretention (rain garden)** — Vegetated depression with engineered soil that filters and infiltrates runoff.
- **Detention / retention pond** — Facility that stores runoff and releases it slowly (detention, dry) or holds a permanent pool (retention, wet).
- **Dual drainage (major / minor system)** — Minor system (pipes) carries frequent storms; major system (roads, overland flow routes) carries large storms.
- **Low impact development (LID)** — Practices that manage runoff close to its source (permeable pavement, green roofs, infiltration trenches).
- **Oil-grit separator (OGS)** — Manufactured chamber that removes sediment and hydrocarbons from runoff.
- **Pre-development peak control** — Requirement that post-development peak flows not exceed pre-development flows.
- **SWMM** — US EPA Storm Water Management Model for runoff and sewer simulation.
- **Total suspended solids (TSS) removal** — Water quality target, e.g., 80% long-term TSS removal ("Enhanced" level in Ontario).

### Water supply and distribution

- **Average day / maximum day / peak hour demand** — Water demand design values; peaking factors scale average demand.
- **Booster pumping station** — Station raising pressure in part of a distribution system.
- **Chlorine residual** — Remaining disinfectant concentration that protects water in the distribution system.
- **Fire flow** — Water flow needed for firefighting at a minimum residual pressure (often 140 kPa).
- **Guidelines for Canadian Drinking Water Quality** — Health Canada guidance setting maximum acceptable concentrations.
- **Pressure zone** — Part of a distribution system served at a common hydraulic grade.
- **Water treatment train** — Sequence of processes: coagulation, flocculation, sedimentation, filtration, disinfection.
- **Watermain** — Distribution pipe; materials include PVC, ductile iron and HDPE.

### Wastewater

- **Activated sludge** — Biological treatment using aerated microbial suspension to remove organics.
- **BOD / COD** — Biochemical and chemical oxygen demand; measures of organic pollution.
- **Combined sewer overflow (CSO)** — Discharge of mixed sewage and stormwater when a combined sewer's capacity is exceeded.
- **Force main** — Pressurized sewer pipe downstream of a pump station.
- **Infiltration and inflow (I/I)** — Extraneous groundwater and stormwater entering a sanitary sewer.
- **Invert** — Lowest internal elevation of a pipe or channel.
- **Lift station** — Pumping station that raises wastewater to a higher elevation.
- **Manhole (maintenance hole, MH)** — Access chamber on a sewer.
- **Primary / secondary / tertiary treatment** — Physical settling, biological treatment, then advanced polishing (nutrient removal, filtration).
- **Self-cleansing velocity** — Minimum velocity (about 0.6 m/s) that prevents solids from settling in sewers.
- **Wastewater Systems Effluent Regulations (WSER)** — Federal regulations under the Fisheries Act setting effluent limits for municipal wastewater.

## 16. Dams, coastal and river engineering

- **Canadian Dam Association (CDA) Dam Safety Guidelines** — National guidance classifying dams by consequence and setting design flood and earthquake criteria.
- **Embankment dam** — Dam of compacted earth or rockfill, with an impervious core or facing.
- **Freeboard** — Vertical distance between design water level and the top of a dam, levee or channel.
- **Inflow design flood (IDF)** — Flood a dam must pass safely; can be up to the probable maximum flood (PMF).
- **Probable maximum precipitation / flood (PMP / PMF)** — Theoretical largest rainfall and resulting flood for a basin.
- **Riprap** — Layer of large angular stone protecting slopes and channels against erosion.
- **Seepage** — Flow of water through or under a dam or levee; controlled with cutoffs, filters and drains.
- **Spillway** — Structure that releases excess flood water from a reservoir.
- **Stilling basin** — Structure below a spillway where a hydraulic jump dissipates energy.
- **Breakwater / groyne / seawall / revetment** — Coastal structures that shelter, trap sediment, or protect shorelines.
- **Longshore drift** — Sediment transport along a coast by waves approaching at an angle.
- **Significant wave height (Hs)** — Mean height of the highest one-third of waves.

## 17. Transportation: geometric design

- **Cross-section elements** — Travel lanes, shoulders, medians, curbs, ditches, boulevards and sidewalks.
- **Cross slope (crown)** — Transverse slope of a road surface that drains water, typically 2%.
- **Decision sight distance** — Sight distance needed for unexpected or complex decisions, longer than stopping sight distance.
- **Design speed** — Speed chosen to set geometric features; usually above the posted speed.
- **Design vehicle** — Vehicle whose dimensions and turning path govern design, e.g., WB-20 tractor-semitrailer, passenger car (P), single-unit truck.
- **Horizontal curve** — Circular arc joining tangents in plan; radius is related to design speed, superelevation and side friction.
- **Interchange** — Grade-separated junction (diamond, partial cloverleaf (parclo), cloverleaf, diverging diamond, directional).
- **K-value** — Length of vertical curve per percent change in grade; used to meet sight distance requirements.
- **Level of service (LOS)** — Letter grade from A (free flow) to F (breakdown) describing operating conditions.
- **Passing sight distance** — Sight length needed to complete a passing manoeuvre on a two-lane road.
- **Roundabout** — Circular intersection with yield-at-entry and counter-clockwise circulation in Canada.
- **Spiral (transition) curve** — Curve of gradually changing radius between a tangent and a circular curve.
- **Stopping sight distance (SSD)** — Distance needed to perceive, react and brake to a stop.
- **Superelevation (e)** — Banking of a roadway on a curve to counter centrifugal force.
- **TAC Geometric Design Guide for Canadian Roads** — Transportation Association of Canada's national road design guide.
- **Vertical curve (crest / sag)** — Parabolic curve joining grades in profile.

## 18. Transportation: traffic engineering

- **AADT (annual average daily traffic)** — Total yearly traffic volume divided by 365.
- **Capacity** — Maximum sustainable hourly flow through a section under prevailing conditions.
- **Clear zone** — Traversable roadside area kept free of hazards so errant vehicles can recover.
- **Cycle length / phase / split** — Signal timing terms: time for a full sequence, a set of movements served together, and the green share for a phase.
- **Design hour volume (DHV)** — Hourly volume used for design, often the 30th highest hour of the year.
- **Headway** — Time between successive vehicles passing a point.
- **Highway Capacity Manual (HCM)** — Transportation Research Board reference for capacity and LOS analysis.
- **MUTCDC** — Manual of Uniform Traffic Control Devices for Canada (TAC).
- **Origin-destination (O-D) study** — Survey of where trips start and end.
- **Peak hour factor (PHF)** — Hourly volume divided by four times the peak 15-minute volume.
- **Saturation flow** — Maximum flow rate per lane during green at a signal.
- **Synchro / Vissim / Aimsun** — Common traffic signal and microsimulation software.
- **Traffic impact study (TIS / TIA)** — Assessment of how a development affects traffic and what mitigation is needed.
- **Volume-to-capacity ratio (v/c)** — Demand divided by capacity; values near 1 indicate congestion.
- **Warrant** — Criteria that must be met before installing a control such as traffic signals or an all-way stop.

## 19. Pavements and road materials

- **Asphalt cement (binder) / PG grade** — Bitumen binder; performance grade (e.g., PG 58-28) gives high and low design temperatures in °C.
- **Base / subbase course** — Granular layers below the surface course that spread load (e.g., Granular A and B in Ontario).
- **ESAL (equivalent single axle load)** — Number of 80 kN single-axle loads causing the same pavement damage as the mixed traffic.
- **Flexible pavement** — Asphalt surface over granular layers; distributes load through layered stiffness.
- **Frost-susceptible subgrade** — Soil (usually silt) that forms ice lenses and loses strength in spring thaw; addressed with load restrictions and insulation.
- **Hot mix asphalt (HMA) / warm mix asphalt (WMA)** — Asphalt concrete produced at high or reduced temperatures.
- **International Roughness Index (IRI)** — Measure of longitudinal ride quality (m/km).
- **Pavement condition index (PCI)** — 0 to 100 rating of pavement distress.
- **Pavement distresses** — Rutting, fatigue (alligator) cracking, thermal (transverse) cracking, potholes, ravelling, faulting.
- **Resilient modulus (Mr)** — Elastic stiffness of a subgrade or granular material under repeated loading.
- **Rigid pavement** — Portland cement concrete slab; jointed plain (JPCP) or continuously reinforced (CRCP).
- **Superpave** — Asphalt mix design system using gyratory compaction and PG binders.
- **AASHTO 93 / AASHTOWare Pavement ME** — Empirical and mechanistic-empirical pavement design methods.
- **Dowel bar / tie bar** — Smooth bars transferring load across transverse joints; deformed bars holding longitudinal joints together.
- **Mill and overlay** — Rehabilitation removing the top asphalt and placing new asphalt.

## 20. Construction materials and testing

- **Admixture** — Ingredient added to concrete to change its properties: air-entraining, water-reducing, superplasticizer, retarder, accelerator.
- **Aggregate** — Granular material (sand, gravel, crushed stone) used in concrete, asphalt and base courses.
- **Air content** — Percentage of entrained air in concrete; required for freeze-thaw durability (typically 5% to 8% for exposure class C-1 or F-1).
- **Alkali-aggregate reaction (AAR / ASR)** — Expansive reaction between alkalis in cement and reactive silica in aggregate.
- **Curing** — Keeping concrete moist and warm so it hydrates and gains strength.
- **Cylinder test** — Compressive test of 100 × 200 mm or 150 × 300 mm concrete cylinders at specified ages.
- **Hot / cold weather concreting** — Measures to protect concrete placed in temperature extremes (CSA A23.1 limits).
- **Maturity method** — Estimating in-place concrete strength from its temperature history.
- **Mill certificate (mill test report)** — Steel manufacturer's document certifying chemical and mechanical properties.
- **Nuclear densometer** — Gauge measuring in-place density and moisture of compacted soil or asphalt.
- **Ready-mix concrete** — Concrete batched at a plant and delivered in mixer trucks.
- **Slump test** — Measure of fresh concrete workability using a cone.
- **Supplementary cementing materials (SCM)** — Fly ash, slag, silica fume and similar materials replacing part of the cement.
- **Portland-limestone cement (GUL)** — Cement with up to 15% limestone and a lower carbon footprint; increasingly the Canadian default over GU.
- **Shotcrete** — Concrete sprayed pneumatically onto a surface (wet or dry process).
- **Weathering steel** — Steel alloy that forms a protective rust patina, used without paint.

## 21. Surveying and geomatics

- **Benchmark** — Permanent point of known elevation.
- **Bearing / azimuth** — Direction of a line relative to north; azimuth is measured clockwise from 0° to 360°.
- **Chainage (station)** — Distance along a road or pipeline alignment, e.g., 1+250 means 1250 m.
- **CGVD2013** — Canadian Geodetic Vertical Datum of 2013, a geoid-based height datum replacing CGVD28.
- **Control survey** — Network of precisely located points used to reference other surveys.
- **Cut and fill** — Volumes of earth to be excavated and placed to reach design grade.
- **GNSS / RTK** — Global Navigation Satellite Systems; real-time kinematic positioning gives centimetre accuracy.
- **LiDAR** — Laser scanning that produces dense point clouds; airborne, mobile or terrestrial.
- **NAD83(CSRS)** — Canadian Spatial Reference System realization of the North American Datum of 1983.
- **Total station** — Instrument measuring angles and distances electronically.
- **Traverse** — Series of connected survey lines whose lengths and angles are measured.
- **UTM / MTM** — Universal and Modified Transverse Mercator map projections for grid coordinates.
- **Digital terrain model (DTM) / digital elevation model (DEM)** — Gridded or TIN representation of ground surface.

## 22. Construction methods and site works

- **Backfill** — Material placed to refill an excavation or behind a wall.
- **Bedding** — Prepared material directly under and around a buried pipe.
- **Clearing and grubbing** — Removing vegetation, stumps and roots before earthwork.
- **Compaction** — Densifying soil mechanically; specified as a percentage of standard Proctor maximum dry density (SPMDD).
- **Erosion and sediment control (ESC)** — Silt fences, check dams, sediment basins and mulch used to keep sediment on site.
- **Falsework** — Temporary structure supporting formwork or a structure under construction.
- **Formwork** — Moulds that shape fresh concrete until it can support itself.
- **Horizontal directional drilling (HDD)** — Trenchless method of installing pipe along a drilled arc.
- **Microtunnelling / pipe jacking** — Trenchless installation by pushing pipe behind a remotely controlled boring machine.
- **NATM / sequential excavation method (SEM)** — Tunnelling approach that uses ground's self-support with shotcrete and monitoring.
- **Reshoring** — Temporary posts supporting recently cast floors while upper floors are built.
- **Slip forming** — Continuous concrete placement with moving forms, used for cores and silos.
- **Tunnel boring machine (TBM)** — Machine that excavates a full tunnel face and installs lining (EPB or slurry types in soft ground).
- **Underpinning** — Strengthening or deepening an existing foundation.

## 23. Project delivery, contracts and management

- **Bid bond / performance bond / labour and material payment bond** — Surety instruments guaranteeing a bid, completion of work, and payment of subcontractors.
- **Building information modelling (BIM)** — Process of creating and managing a shared digital model of a facility; LOD (level of development) describes model maturity.
- **CCDC contracts** — Standard Canadian construction contracts (e.g., CCDC 2 stipulated price, CCDC 5A/5B construction management, CCDC 14/15 design-build).
- **Change order / change directive** — Signed change to contract scope, price or time; a change directive instructs work before price is agreed.
- **Critical path method (CPM)** — Scheduling method that identifies the longest chain of dependent activities, which sets project duration.
- **Design-bid-build (DBB)** — Traditional delivery where design is complete before tendering construction.
- **Design-build (DB)** — Single contract covers design and construction.
- **Earned value management (EVM)** — Cost and schedule tracking using planned value, earned value and actual cost.
- **Float (slack)** — Time an activity can slip without delaying the project (total float) or the next activity (free float).
- **Holdback** — Percentage of payments retained (10% under most provincial prompt payment and construction lien acts) to protect lien claimants.
- **Integrated project delivery (IPD)** — Collaborative contract sharing risk and reward among owner, designer and builder.
- **Progressive design-build** — Design-build in which the price is set after design reaches a defined stage.
- **Public-private partnership (P3)** — Long-term contract where a private consortium designs, builds, finances and often operates infrastructure.
- **Request for information (RFI)** — Formal question from contractor to designer during construction.
- **Shop drawings** — Fabricator or supplier drawings that show how components will be made and installed, reviewed by the designer.
- **Substantial performance (substantial completion)** — Point at which work is ready for use; triggers holdback release timelines.
- **Tender (bid)** — Formal offer to perform work for a price.
- **Work breakdown structure (WBS)** — Hierarchical decomposition of project scope into work packages.

## 24. Canadian codes, standards and regulatory terms

- **Acceptable solutions / alternative solutions** — In the objective-based NBCC, acceptable solutions are the prescriptive provisions in Division B; an alternative solution must show at least the same level of performance and is accepted by the authority having jurisdiction.
- **Authority having jurisdiction (AHJ)** — Body (usually a municipal building department) that enforces the code and issues permits.
- **Canadian Board for Harmonized Construction Codes (CBHCC)** — Body that, with provinces and territories, approves the national model codes; NRC publishes them.
- **CHBDC (CSA S6)** — Canadian Highway Bridge Design Code; S6:25 is the latest edition, with a companion Commentary (S6.1).
- **CSA A23.1 / A23.2** — Concrete materials and methods of construction / test methods for concrete.
- **CSA A23.3** — Design of concrete structures (2024 edition is current).
- **CSA A371 / S304** — Masonry construction for buildings / design of masonry structures.
- **CSA G30.18 / G40.21** — Reinforcing bar steel / structural-quality steel (e.g., 400W rebar, 350W steel).
- **CSA O86** — Engineering design in wood.
- **CSA S16** — Design of steel structures (2024 edition is current).
- **CSA S136** — North American specification for cold-formed steel members.
- **CSA W59 / W47.1** — Welded steel construction / certification of welding companies (CWB certification).
- **Division A / B / C (NBCC)** — Compliance and objectives / acceptable solutions (technical requirements) / administrative provisions.
- **Engineers Canada / provincial regulators** — National body and provincial associations (e.g., PEO, OIQ, APEGA, EGBC) that license P.Eng.s and set practice guidelines.
- **Functional statements and objectives** — NBCC framework linking each requirement to what it must achieve (safety, health, accessibility, fire and structural protection, environment, energy).
- **Major occupancy group (A to F)** — NBCC building use classification: A assembly, B care/detention, C residential, D business, E mercantile, F industrial (F1 high-hazard to F3 low-hazard).
- **National Building Code of Canada (NBCC)** — Model code published by NRC; provinces adopt it with or without changes (e.g., Ontario Building Code, BC Building Code, Quebec Construction Code, Alberta Building Code).
- **National Energy Code of Canada for Buildings (NECB)** — Model code for building energy efficiency; NBCC Part 9 Section 9.36 covers houses and small buildings.
- **National Fire Code / National Plumbing Code** — Companion model codes for fire safety in operation and for plumbing.
- **Part 3 / Part 4 / Part 9 (NBCC)** — Fire protection, occupant safety and accessibility / structural design / housing and small buildings.
- **Structural Commentaries (User's Guide – NBCC: Structural Commentaries, Part 4)** — NRC companion explaining Part 4 provisions.
- **Tiered energy performance** — Step-based energy targets in NBCC and NECB that provinces can adopt progressively; NBCC 2025 adds operational GHG emission tiers.
- **Canadian Foundation Engineering Manual (CFEM)** — Canadian Geotechnical Society reference for foundation design practice.
- **Impact Assessment Act / Fisheries Act / Canadian Navigable Waters Act** — Federal laws that can trigger reviews and permits for projects near water or of national significance.
- **Ontario Provincial Standard Specifications and Drawings (OPSS / OPSD)** — Widely used provincial standards for road, sewer and watermain construction (other provinces have their own, e.g., Alberta Transportation, MTQ).

## 25. Abbreviations

| Abbreviation | Meaning |
| --- | --- |
| AADT | Annual average daily traffic |
| AEP | Annual exceedance probability |
| AHJ | Authority having jurisdiction |
| BIM | Building information modelling |
| CCDC | Canadian Construction Documents Committee |
| CFEM | Canadian Foundation Engineering Manual |
| CHBDC | Canadian Highway Bridge Design Code (CSA S6) |
| CLT | Cross-laminated timber |
| CPT | Cone penetration test |
| CSA | CSA Group (formerly Canadian Standards Association) |
| CWB | Canadian Welding Bureau |
| DLA | Dynamic load allowance |
| EGL / HGL | Energy grade line / hydraulic grade line |
| EOR | Engineer of record |
| ESAL | Equivalent single axle load |
| FEA | Finite element analysis |
| GBR | Geotechnical baseline report |
| HSS | Hollow structural section |
| IDF | Intensity-duration-frequency (rainfall) or inflow design flood (dams) |
| LID | Low impact development |
| LOS | Level of service |
| LSD / LRFD | Limit states design / load and resistance factor design |
| MSE | Mechanically stabilized earth |
| MUTCDC | Manual of Uniform Traffic Control Devices for Canada |
| NBCC | National Building Code of Canada |
| NECB | National Energy Code of Canada for Buildings |
| NRC | National Research Council Canada |
| OCR | Overconsolidation ratio |
| OPSS / OPSD | Ontario Provincial Standard Specifications / Drawings |
| OWSJ | Open-web steel joist |
| P.Eng. | Professional Engineer |
| PGA | Peak ground acceleration |
| RFI | Request for information |
| RQD | Rock quality designation |
| SFRS | Seismic force resisting system |
| SLS / ULS | Serviceability / ultimate limit state |
| SPT | Standard penetration test |
| SSD | Stopping sight distance |
| STM | Strut-and-tie model |
| TAC | Transportation Association of Canada |
| TSS | Total suspended solids |
| USCS | Unified Soil Classification System |
| w/cm | Water-to-cementing-materials ratio |

## 26. Sources and further reading

Authoritative references for checking or extending these definitions. Codes and standards are paid documents except where noted; always cite the edition.

**Canadian codes and standards**

- [NRC: National Model Codes (Codes Canada publications)](https://nrc.canada.ca/en/certifications-evaluations-standards/codes-canada/codes-canada-publications) — NBCC, NECB, National Fire and Plumbing Codes; free electronic access.
- [NRC: Proposed changes to the codes](https://codes.nrc-cnrc.gc.ca/en/certifications-evaluations-standards/codes-canada/codes-development-process/proposed_changes.html) — Public review of upcoming code changes.
- [Government of Canada Publications: NBCC 2025 record](https://publications.gc.ca/site/eng/9.950265/publication.html)
- [CSA Group store](https://www.csagroup.org/store/) — A23.1/A23.2, A23.3, S16, S6, O86, S304 and other standards.
- [CSA Group: Codes and Standards for Canadian Infrastructure (PDF)](https://www.csagroup.org/wp-content/uploads/CSAGroupCodesandStandardsforCanadianInfrastructure_Accessible-Apr13.pdf)
- [Canadian Wood Council: CSA S6 overview](https://cwc.ca/articles/csa-s-6-canadian-highway-bridge-design-code/)
- [Transportation Association of Canada (TAC)](https://www.tac-atc.ca/) — Geometric Design Guide, MUTCDC.
- [Canadian Geotechnical Society (CFEM)](https://www.cgs.ca/)
- [Canadian Dam Association](https://cda.ca/)
- [Environment and Climate Change Canada: IDF data](https://climate.weather.gc.ca/prods_servs/engineering_e.html)
- [ClimateData.ca](https://climatedata.ca/) — Climate projections for design.

**Glossaries and dictionaries (online)**

- [US Bureau of Reclamation glossary](https://www.usbr.gov/library/glossary/) — Dams, hydraulics and water resources.
- [FHWA Hot-Mix Asphalt glossary (PDF)](https://www.fhwa.dot.gov/pavement/materials/hmec/pubs/module_i/hmec_glossary.pdf)
- [Ohio DOT bridge preventive maintenance glossary](https://www.dot.state.oh.us/Divisions/Engineering/Structures/bridge%20operations%20and%20maintenance/PreventiveMaintenanceManual/BPMM/Glossary/glossAB.htm)
- [Wikipedia: Glossary of civil engineering](https://en.wikipedia.org/wiki/Glossary_of_civil_engineering) — Broad starting point; verify against primary sources.
- [PBS Building Big glossary](https://www.pbs.org/wgbh/buildingbig/glossary.html) — Plain-language introductions.
- [CCNY Library: Civil engineering dictionaries list](https://library.ccny.cuny.edu/civilengr/dictionaries) — Pointers to print dictionaries.

**Reference texts worth naming in prompts**

- *Reinforced Concrete Design* (CAC Concrete Design Handbook) — Cement Association of Canada.
- *Handbook of Steel Construction* — Canadian Institute of Steel Construction (CISC).
- *Wood Design Manual* — Canadian Wood Council.
- *Canadian Foundation Engineering Manual*, 5th ed. — Canadian Geotechnical Society.
- *Geometric Design Guide for Canadian Roads* — TAC.
- *Highway Capacity Manual*, 7th ed. — Transportation Research Board.

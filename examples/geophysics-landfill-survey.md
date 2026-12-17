# Example: buried landfill survey (geophysics)

- **Discipline:** geophysics (primary), geotechnical and geology (secondary)
- **Target model:** ChatGPT (GPT family)
- **Glossary sections used:** geophysics: Survey design & QA/QC, Electromagnetic (EM) methods, Magnetics, DC resistivity, Ground-penetrating radar; geotechnical-and-geodesy: Site investigation, Geodesy & datums

## Rough request

> There's an old dump buried somewhere on this property we want to build on. I want to use geophysics to find where it ends. Write me a prompt so ChatGPT can plan the survey.

## Machine reasoning (not shown to the user)

- **Goal:** know where buried waste is so the development can avoid or remediate it. **Deliverable:** a geophysical survey design. **Risk:** moderate (environmental and geotechnical decisions follow from it).
- **Clarify or assume:** site size, setting and soil type change the method choice, but a good prompt can make them variables. No questions asked.
- **Elevation:** "find where it ends" is *lateral delineation of the waste-fill boundary*, plus *thickness or base of fill*. A practitioner would pair a fast reconnaissance method (frequency-domain EM, magnetics) with a 2D imaging method (ERT) on selected lines, consider GPR only where ground is not conductive, plan for cultural noise, diurnal correction, repeat lines, and ground-truthing with test pits or boreholes.

## Machine output

### How I read your request

You want ChatGPT to act as a near-surface geophysicist and design a survey that maps the edges, and ideally the thickness, of buried historical waste on a development property, before anyone digs.

### The prompt

```
You are a senior near-surface geophysicist who designs environmental and geotechnical site investigations in Canada. You write survey designs that a field crew can carry out without further questions.

Task: Design a geophysical investigation to delineate the lateral extent of buried historical waste fill on a development property and, where possible, estimate fill thickness.

Site information:
- Location and setting: <SITE_LOCATION_AND_SETTING>
- Approximate survey area: <AREA_HECTARES> ha
- Known or suspected waste: <WASTE_HISTORY> (age, likely contents such as domestic refuse, metal, construction debris)
- Surficial geology and soil type: <SOILS> (e.g. glacial till, clay, sand)
- Depth to groundwater, if known: <WATER_TABLE_DEPTH>
- Site constraints: <CONSTRAINTS> (fences, buried utilities, power lines, buildings, vegetation, access)
- Equipment available or budget: <EQUIPMENT_OR_BUDGET>

Requirements:
1. Recommend a combination of methods and justify each by the physical property contrast it exploits between waste fill and native ground. Consider at least: frequency-domain EM (apparent conductivity and in-phase response, e.g. EM31/EM38-class instruments), total-field or vertical-gradient magnetics, 2D electrical resistivity tomography (ERT), and ground-penetrating radar. Say which methods are unsuitable for this site and why (for example GPR signal attenuation in conductive clay or leachate-affected ground).
2. For each method, specify: line orientation (relative to the expected fill boundary), line spacing, station interval or sampling rate, instrument configuration (coil orientation and spacing, sensor height, electrode array type and spacing), and expected depth of investigation.
3. Specify ERT lines that cross the suspected boundary, and choose between dipole-dipole, Wenner and Wenner-Schlumberger arrays with reasons based on target geometry and noise.
4. Address noise and data quality: cultural interference from metal and power lines, magnetic diurnal correction with a base station, repeat lines and tie lines for QA/QC, and how to flag noisy data.
5. Define positioning: GNSS method and accuracy, and coordinates in NAD83(CSRS) / UTM zone <UTM_ZONE> with heights in CGVD2013.
6. Describe processing and interpretation: gridding, filtering, inversion approach and regularisation for ERT, how anomalies will be classified as fill versus native ground, and the non-uniqueness of the interpretation.
7. Recommend ground-truthing (test pits or boreholes) at specific anomaly types to calibrate the interpretation.
8. Note field safety items specific to landfills: landfill gas, utility locates before any intrusive work, and sharps or contaminated material.

Output format:
- Section 1: Summary of recommended approach (one paragraph).
- Section 2: Method selection table with columns: Method | Property contrast | Target | Suitability on this site | Reason.
- Section 3: Survey parameters table with columns: Method | Line orientation | Line spacing (m) | Station interval (m) | Configuration | Approx. depth of investigation (m).
- Section 4: QA/QC and positioning plan.
- Section 5: Processing and interpretation plan.
- Section 6: Ground-truthing plan.
- Section 7: Deliverables list (maps, sections, report) and an estimated field duration.
- Section 8: Assumptions and limitations.

If the site information is too thin to fix a parameter, give a recommended value with the assumption it rests on, rather than leaving it blank. If a method cannot be judged without more data, say what data is needed.

Before finishing, check that every parameter has units, every method's choice is tied to a physical property contrast, and the line spacing is fine enough to resolve the smallest target you claim to detect.
```

### Fill these in

- `<SITE_LOCATION_AND_SETTING>`: e.g. "rural lot near Peterborough, Ontario, former farm dump"
- `<AREA_HECTARES>`: e.g. 2.5
- `<WASTE_HISTORY>`: anything known from air photos, records or neighbours
- `<SOILS>`, `<WATER_TABLE_DEPTH>`: from a geotechnical report or soil maps if available
- `<CONSTRAINTS>`, `<EQUIPMENT_OR_BUDGET>`: what limits the field work
- `<UTM_ZONE>`: e.g. 17N for most of southern Ontario

### Assumptions I made

- The site is in Canada, so coordinates and heights use NAD83(CSRS) and CGVD2013.
- The receiving model has no site data beyond what you paste in.

### Why it is built this way

- Asks for methods to be justified by **physical property contrast**, which is how geophysicists actually choose methods and stops generic answers.
- Pairs **reconnaissance** (EM, magnetics) with **2D imaging** (ERT) so you get both the boundary in plan and the fill thickness in section.
- Forces concrete **survey parameters** (line spacing, station interval, array type) instead of vague advice.
- Builds in **QA/QC, diurnal correction and ground-truthing**, the steps beginners skip.
- States **non-uniqueness** and requires an assumptions section, so the result is honest about uncertainty.

### Tips for running it

Use a reasoning model at high effort. Paste in any air photos, site plans or borehole logs above the prompt. Follow-up prompt idea: give the model your collected data summary and ask it to draft the interpretation section of the report.

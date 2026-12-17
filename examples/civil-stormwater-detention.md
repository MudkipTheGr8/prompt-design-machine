# Example: stormwater detention pond (civil engineering)

- **Discipline:** civil engineering (water resources)
- **Target model:** Claude
- **Glossary sections used:** civil-engineering §13 Hydrology, §14 Hydraulics and open-channel flow, §15 Stormwater, water supply and wastewater, §24 Canadian codes and regulatory terms

## Rough request

> I'm building a small subdivision and the town wants stormwater management. Make a prompt for Claude to help me size a pond.

## Machine reasoning (not shown to the user)

- **Goal:** get a stormwater management facility sized well enough to start a design and discuss with the municipality. **Deliverable:** a preliminary stormwater management (SWM) design brief with calculations. **Risk:** high (flooding, regulatory approval), so the prompt requires stated assumptions and professional review.
- **Clarify or assume:** the design criteria (which storms, release rates, quality targets) come from the municipality and conservation authority. They change the answer, but the user can paste them in, so they become variables instead of questions. The IDF source is also a variable. No standard values were invented.
- **Elevation:** "size a pond" becomes *quantity control* (post-development peak flow at or below pre-development for each design storm), *quality control* (TSS removal level), a *stage-storage-discharge* relationship, an *outlet control structure* sized with orifice and weir equations, an *emergency spillway* and *freeboard*. Peak flows by the *rational method* for small catchments, or a hydrograph method where storage routing matters.

## Machine output

### How I read your request

You want Claude to act as a water resources engineer and produce a preliminary sizing of a stormwater detention facility for a small subdivision, using your municipality's criteria, so you have numbers to take into design and approval.

### The prompt

```
<role>
You are a professional engineer specialising in municipal stormwater management in Canada. You prepare preliminary stormwater management (SWM) design briefs that a reviewing engineer can check line by line.
</role>

<inputs>
<site>
- Location: <MUNICIPALITY_AND_PROVINCE>
- Total drainage area: <AREA_HA> ha
- Pre-development land use and cover: <PRE_DEV_LAND_USE>
- Post-development land use and imperviousness: <POST_DEV_LAND_USE>
- Soils / hydrologic soil group: <SOILS>
- Topography and outlet: <SLOPES_AND_RECEIVING_OUTLET>
</site>
<design_criteria>
<PASTE_MUNICIPAL_AND_CONSERVATION_AUTHORITY_CRITERIA>
(design storms and return periods, allowable release rates, water quality protection level, erosion control, any required method or software)
</design_criteria>
<rainfall>
<IDF_DATA_OR_SOURCE> (IDF curve parameters or table, with source and station)
</rainfall>
</inputs>

<task>
Prepare a preliminary sizing of a stormwater management facility that meets the design criteria above for the post-development condition.
</task>

<instructions>
1. Delineate the calculation: pre-development and post-development catchments, runoff coefficients or curve numbers with their source, and time of concentration with the method used (state the formula).
2. Compute pre- and post-development peak flows for each design storm. Use the rational method if the catchment is small enough for it to be appropriate under the stated criteria; otherwise use a hydrograph method and name it. Justify the choice.
3. Estimate the storage volume needed to hold post-development peaks at or below the allowable release rate for each storm, using a method you name (for example modified rational method or hydrograph routing), and show the governing storm.
4. If water quality control is required, size the permanent pool and extended detention volumes against the stated protection level, citing the guideline the criteria refer to.
5. Develop a stage-storage-discharge table for a trial pond geometry (bottom area, side slopes, depth) and size the outlet control structure using orifice and weir equations, stating the discharge coefficients you assume.
6. Size an emergency spillway for the event named in the criteria and state the freeboard provided.
7. Note design checks you could not complete from the inputs (for example downstream capacity, groundwater, erosion thresholds) as open items.
</instructions>

<output_format>
A design brief with these sections: 1. Summary of results (table of storms with pre-development peak, post-development uncontrolled peak, controlled release, and storage used). 2. Design criteria applied. 3. Hydrology calculations. 4. Storage sizing. 5. Pond geometry and stage-storage-discharge table. 6. Outlet structure and spillway. 7. Assumptions, limitations and open items. Show every formula once with symbols defined, then the numbers. Use SI units (ha, m³, m³/s, mm/h, m).
</output_format>

<rules>
- Use only the criteria and rainfall data supplied. If a needed value is missing, state the assumption you use and flag it in section 7 rather than presenting it as a requirement.
- Do not quote a guideline clause or numeric criterion from memory as if it applies; tie every criterion to the inputs.
- Mark the document as a preliminary design for review and sealing by a licensed professional engineer before submission or construction.
</rules>

Before finishing, check that units are consistent through every calculation, that controlled release is at or below the allowable rate for every storm, and that the stage-storage-discharge table reaches the governing storage volume with the stated freeboard.
```

### Fill these in

- `<MUNICIPALITY_AND_PROVINCE>`: sets which guidelines apply
- `<AREA_HA>`, `<PRE_DEV_LAND_USE>`, `<POST_DEV_LAND_USE>`, `<SOILS>`, `<SLOPES_AND_RECEIVING_OUTLET>`: from your site plan and soils report
- `<PASTE_MUNICIPAL_AND_CONSERVATION_AUTHORITY_CRITERIA>`: copy the actual text of the town's SWM criteria
- `<IDF_DATA_OR_SOURCE>`: the IDF curve your municipality requires, with its station

### Assumptions I made

- The project is in Canada and the town has written SWM criteria you can paste in.
- You want a preliminary design, not stamped drawings.

### Why it is built this way

- Splits the job into **quantity control, quality control, outlet sizing and spillway**, which is how a real SWM brief is organised.
- Makes the **design criteria and IDF data inputs**, so no standard is invented or misremembered.
- Requires the **governing storm** and a **stage-storage-discharge table**, the parts a reviewer checks first.
- Builds in **open items** and a **professional-review line**, because this is safety- and approval-critical work.

### Tips for running it

Use Claude with high effort, or extended thinking, and attach the criteria document and site plan. Follow-up prompt idea: ask a second instance to review the brief as the municipality's reviewing engineer and list deficiencies.

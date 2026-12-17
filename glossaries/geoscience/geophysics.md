---
title: Applied geophysics glossary
discipline: geophysics
last_updated: 2026-12-17
---

# Applied geophysics glossary

Working definitions for near-surface, mining, engineering and exploration geophysics, paraphrased in our own words from the references in [sources.md](sources.md). Formulas are rules of thumb for checking prompts and outputs, not substitutes for a textbook. SI units are used unless the field convention differs (e.g. mGal, nT).

**Sections:** [General concepts & signal processing](#general-concepts--signal-processing) · [Survey design & QA/QC](#survey-design--qaqc) · [Seismic refraction](#seismic-refraction) · [Seismic reflection](#seismic-reflection) · [Surface waves & passive seismic](#surface-waves--passive-seismic) · [Earthquake seismology](#earthquake-seismology) · [Gravity](#gravity) · [Magnetics](#magnetics) · [Resistivity](#dc-resistivity) · [Induced polarization](#induced-polarization-ip) · [Electromagnetics](#electromagnetic-em-methods) · [Magnetotellurics](#magnetotellurics-mt) · [Ground-penetrating radar](#ground-penetrating-radar-gpr) · [Radiometrics](#radiometrics-gamma-ray-spectrometry) · [Borehole geophysics](#borehole-geophysics--well-logging) · [Modelling & inversion](#modelling--inversion) · [Physical properties](#physical-properties-of-rocks)

---

## General concepts & signal processing

- **Active / passive method**: Uses an artificial source (hammer, transmitter) / measures natural fields (gravity, magnetics, MT, ambient noise).
- **Potential-field methods**: Gravity and magnetics; fields obey Laplace's equation, so there is inherent non-uniqueness in interpretation.
- **Anomaly**: Departure of a measurement from the expected background, caused by a contrast in a physical property.
- **Physical property contrast**: Difference in density, susceptibility, conductivity, velocity, chargeability etc. that makes a target detectable.
- **Signal-to-noise ratio (SNR)**: Strength of wanted signal relative to noise; improved by stacking, filtering and survey design.
- **Cultural noise**: Interference from infrastructure (power lines, pipelines, fences, vehicles, buildings).
- **Stacking**: Summing repeat measurements to boost SNR (noise falls roughly with √N).
- **Sampling interval / Nyquist frequency**: Spacing of samples / highest frequency (half the sampling rate) that can be represented without aliasing.
- **Aliasing**: Distortion where under-sampled high frequencies appear as false low frequencies; applies in time and in space (station spacing).
- **Fourier transform / spectrum**: Representation of data as sums of sinusoids; amplitude and phase spectra.
- **Wavenumber**: Spatial frequency (cycles or radians per metre).
- **Filtering**: Low-pass, high-pass, band-pass, notch (e.g. 60 Hz power-line noise in North America), median and spatial filters.
- **Convolution / deconvolution**: Mathematical combination of signals (e.g. wavelet with reflectivity) / its reversal to sharpen data.
- **Upward / downward continuation**: Transforming potential-field data to a higher or lower observation surface; up smooths, down sharpens and amplifies noise.
- **Regional–residual separation**: Removing the broad (deep) field to isolate shallow (local) anomalies.
- **Gridding**: Interpolating scattered data to a regular grid (minimum curvature, kriging, bi-directional).
- **Levelling / tie lines**: Correcting line-to-line offsets in airborne surveys using cross-lines.
- **Depth of investigation (DOI)**: Depth below which data no longer constrain the model meaningfully.
- **Resolution**: Smallest separation or size at which features can be distinguished.
- **Ground truth**: Direct geological information (outcrop, drilling) used to calibrate interpretation.

## Survey design & QA/QC

- **Line / station spacing**: Distance between survey lines / readings; should be smaller than half the target width to avoid missing it.
- **Grid / baseline / tie line**: Survey layout; baseline is the reference line from which survey lines are turned off.
- **Base station**: Fixed instrument to monitor time variations (gravity drift, diurnal magnetics) or provide GNSS corrections.
- **Repeat readings**: Re-occupying stations to estimate precision.
- **Loop (gravity)**: Sequence starting and ending at a base to measure drift.
- **Positioning**: GNSS (RTK, PPP) or total station coordinates and elevations for every station; elevation accuracy is critical for gravity.
- **Forward modelling for design**: Simulating the expected response of a target to choose method, spacing and array.
- **Daily log / field QC**: Record of instrument settings, noise, weather, problems; daily data checks before leaving site.
- **Deliverables**: Raw and processed data, maps, sections, models and a logistics and interpretation report (provincial assessment reports in Canada have specific requirements).
- **Airborne survey terms**: Flight line, tie line, terrain clearance (sensor height), drape, lag correction, heading correction, compensation (aircraft magnetic noise).
- **UAV (drone) geophysics**: Magnetic, radiometric, GPR or EM surveys flown from drones at low altitude.

## Seismic refraction

- **P-wave (compressional, primary)**: Fastest body wave; particle motion parallel to propagation; travels through solids and fluids.
- **S-wave (shear, secondary)**: Slower body wave; motion perpendicular to propagation; does not travel in fluids. SH and SV polarizations.
- **Seismic velocity**: Speed of waves; depends on elastic moduli and density (e.g. dry sand ~300–600 m/s P, saturated sediments ~1500 m/s+, fresh crystalline rock >5000 m/s).
- **Snell's law**: sin θ1 / V1 = sin θ2 / V2 governs bending of rays across an interface.
- **Critical angle / critical refraction**: Incidence angle (sin ic = V1/V2) at which the refracted ray travels along the interface.
- **Head wave**: Critically refracted wave travelling along a faster layer and radiating back to the surface.
- **First break (first arrival)**: Earliest arrival on a trace; picking first breaks is the core refraction task.
- **Travel-time curve (time–distance plot)**: First-arrival time versus offset; slopes give inverse velocities.
- **Direct wave**: Wave travelling straight through the top layer from source to receiver.
- **Crossover distance**: Offset where the refracted arrival overtakes the direct wave.
- **Intercept time**: Time-axis intercept of a refractor's travel-time line; used to compute depth.
- **Delay time**: Extra time a ray spends travelling down to and up from a refractor compared with travel along it.
- **Reciprocal time**: Travel time between two shot points, identical in both directions; used to check picks.
- **Forward / reverse shots**: Shots at each end of a spread; needed to resolve dipping layers.
- **Plus–minus method / Generalized Reciprocal Method (GRM)**: Classic methods using forward and reverse times to map irregular refractors.
- **Refraction tomography**: Inversion of many first-break picks into a 2D/3D velocity model; handles gradients.
- **Hidden layer**: Layer too thin to produce first arrivals, so it is missed.
- **Velocity inversion (blind layer)**: Slower layer beneath a faster one; produces no head wave and causes depth errors.
- **Spread / geophone / channel / offset**: Receiver line / sensor / recording channel / source-receiver distance.
- **Geophone natural frequency**: e.g. 4.5 Hz phones for surface waves, 14–40 Hz for refraction and reflection.
- **Seismograph / trigger / record length / sample rate**: Recorder / start signal from source / recording duration / time between samples.
- **Sources**: Sledgehammer on plate, weight drop, accelerated weight drop, shotgun/Betsy source, explosives, vibroseis.
- **Rippability**: Ease of excavating rock without blasting, estimated from P-wave velocity.

## Seismic reflection

- **Reflection**: Energy returned from a boundary with an acoustic impedance contrast.
- **Acoustic impedance (Z)**: Density × velocity.
- **Reflection coefficient**: (Z2 − Z1)/(Z2 + Z1) at normal incidence; sign gives polarity.
- **Two-way travel time (TWT)**: Time from surface to reflector and back.
- **Shot gather / receiver gather / CMP gather**: Traces sorted by common source / receiver / midpoint.
- **CMP (common midpoint) / CDP**: Traces sharing the same midpoint (and, for flat layers, depth point).
- **Fold**: Number of traces summed into one CMP stack.
- **Normal moveout (NMO)**: Increase of reflection time with offset; corrected using stacking velocity.
- **Velocity analysis / semblance**: Picking velocities that best flatten reflections.
- **RMS / interval / stacking velocity**: Root-mean-square velocity to a reflector / velocity of an individual layer (via Dix equation) / velocity that best stacks a CMP.
- **Dip moveout (DMO)**: Correction for dip effects before stacking.
- **Stack**: Sum of NMO-corrected traces in a CMP gather.
- **Migration**: Repositions dipping events and collapses diffractions to true positions (time or depth migration, Kirchhoff, RTM).
- **Static corrections (statics)**: Time shifts for elevation and near-surface weathering variations.
- **Weathering layer (low-velocity layer)**: Slow, variable near-surface zone.
- **Deconvolution**: Compresses the wavelet and attenuates short-period multiples.
- **AGC (automatic gain control)**: Time-varying amplitude scaling for display.
- **Multiples**: Energy reflected more than once (surface, interbed, peg-leg).
- **Ground roll**: High-amplitude, low-velocity surface waves that obscure reflections; removed with f-k filtering or arrays.
- **f-k (frequency–wavenumber) filter**: Removes events based on apparent velocity.
- **Wavelet / zero-phase / minimum-phase**: Seismic pulse shape and its phase character.
- **Vertical resolution (tuning thickness)**: About a quarter of the dominant wavelength.
- **Fresnel zone**: Area of a reflector contributing to a reflection; limits lateral resolution before migration.
- **Synthetic seismogram / well tie**: Modelled trace from well logs used to tie seismic to geology.
- **Horizon / seismic facies / attribute**: Interpreted reflector / reflection character / derived measure (amplitude, coherence, curvature).
- **AVO (amplitude variation with offset)**: Change of reflection amplitude with offset; indicates fluid and lithology.
- **3D / 4D seismic**: Volume survey / repeated 3D surveys to monitor change.
- **VSP (vertical seismic profile)**: Receivers in a borehole, source at surface.
- **Crosshole / downhole seismic**: Source and receivers in boreholes for engineering velocity profiles.
- **High-resolution (shallow) reflection**: Engineering-scale reflection for bedrock and faults in the upper ~10s–100s of metres.

## Surface waves & passive seismic

- **Rayleigh wave**: Surface wave with retrograde elliptical motion in the vertical plane; dominant in ground roll.
- **Love wave**: Horizontally polarized surface wave in layered media.
- **Dispersion**: Velocity varying with frequency; longer wavelengths sample deeper.
- **Phase velocity / group velocity**: Speed of individual phase / of energy packet.
- **Dispersion curve**: Phase velocity versus frequency, picked from data and inverted for a Vs profile.
- **MASW (multichannel analysis of surface waves)**: Active-source method using a linear array to obtain a 1D or pseudo-2D shear-wave velocity profile.
- **Fundamental mode / higher modes**: Lowest-order and higher-order surface-wave propagation modes; mixing modes causes errors.
- **Passive MASW / ReMi (refraction microtremor) / SPAC / F-K array**: Methods using ambient noise to reach deeper Vs.
- **HVSR (horizontal-to-vertical spectral ratio)**: Single-station ambient-noise method estimating site resonant frequency; with a Vs, gives depth to a strong impedance contrast (often bedrock).
- **Vs30**: Time-averaged shear-wave velocity of the top 30 m; basis of seismic site classification.
- **Site class**: Building-code soil category (classes A–E/F in NBCC and ASCE 7) from Vs30 or SPT/su; the 2020 National Building Code of Canada also allows Vs30 to be used directly.
- **Site amplification**: Increase of shaking in soft soils compared with rock.

## Earthquake seismology

- **Hypocentre (focus) / epicentre**: Point of rupture initiation / point on the surface above it.
- **Magnitude**: Measure of earthquake size; moment magnitude (Mw) is standard; local magnitude (ML, Nuttli mN in eastern Canada) also used.
- **Intensity**: Shaking effects at a place (Modified Mercalli Intensity, MMI).
- **Seismic moment (M0)**: Rigidity × rupture area × average slip.
- **Focal mechanism (beach ball)**: Fault orientation and slip type inferred from first-motion polarities or waveforms.
- **Aftershock / foreshock / swarm**: Earthquakes after / before a mainshock / clustered without a clear mainshock.
- **PGA / PGV / spectral acceleration (Sa)**: Peak ground acceleration / velocity / response of a damped oscillator at a given period.
- **Seismic hazard (PSHA)**: Probability of exceeding ground-motion levels; Canada's model is maintained by NRCan (seismic hazard maps in the NBCC).
- **Cascadia Subduction Zone**: Major megathrust off BC capable of M9 earthquakes.
- **Induced seismicity**: Earthquakes caused by human activity (fluid injection, hydraulic fracturing, mining).
- **Microseismic monitoring**: Detecting small events in mines, reservoirs and around injection wells.
- **Seismometer / accelerometer**: Velocity sensor (broadband or short-period) / strong-motion sensor.

## Gravity

- **Gravimeter**: Relative instrument measuring tiny changes in gravity (e.g. Scintrex CG-5/CG-6, LaCoste & Romberg); absolute gravimeters measure g directly.
- **Gal / mGal / µGal**: 1 Gal = 1 cm/s²; 1 mGal = 10⁻⁵ m/s². Earth's g ≈ 980,000 mGal.
- **Instrument drift**: Slow change in reading over time; corrected by repeat base readings.
- **Earth tide**: Periodic gravity change (up to ~0.3 mGal) from Sun and Moon; corrected computationally.
- **Normal (theoretical) gravity**: Expected gravity on the reference ellipsoid at a latitude (latitude correction).
- **Free-air correction**: Adjusts for height above the datum: about 0.3086 mGal per metre.
- **Bouguer correction**: Removes attraction of rock between station and datum, modelled as an infinite slab: about 0.04193 × ρ mGal/m (ρ in g/cm³); standard crustal density 2.67 g/cm³.
- **Terrain correction**: Accounts for nearby hills and valleys using a DEM (Hammer zones historically).
- **Free-air anomaly / Bouguer anomaly / complete Bouguer anomaly**: Gravity after latitude and free-air corrections / plus slab correction / plus terrain correction.
- **Isostatic residual anomaly**: Bouguer anomaly with the effect of isostatic roots removed.
- **Nettleton method**: Choosing Bouguer density that minimizes correlation with topography.
- **Density contrast**: Difference between target and host density, drives anomaly size.
- **Excess mass**: Total anomalous mass from integrating the anomaly (Gauss's theorem), independent of shape.
- **Gravity gradiometry (FTG, Falcon AGG)**: Measuring spatial derivatives of gravity (Eötvös units, 1 E = 10⁻⁹ s⁻²) for higher resolution airborne surveys.
- **Microgravity**: High-precision (µGal) ground surveys for voids, karst, sinkholes.
- **Time-lapse gravity**: Repeat surveys tracking mass change (groundwater, reservoirs, volcanoes).
- **Canadian Gravity Standardization Network (CGSN)**: National network of gravity control stations maintained by NRCan.

## Magnetics

- **Geomagnetic field**: Earth's main field (~25,000–65,000 nT), described by total intensity (F or TMI), inclination (I), declination (D).
- **Nanotesla (nT)**: Standard unit of magnetic field in surveys (formerly gamma).
- **IGRF**: International Geomagnetic Reference Field model; subtracted to get the anomaly.
- **Total magnetic intensity (TMI) / residual magnetic intensity (RMI)**: Measured total field / field after IGRF removal.
- **Diurnal variation**: Daily field change (tens of nT) from ionospheric currents; corrected with a base-station magnetometer.
- **Magnetic storm**: Rapid, large field variations during solar activity; surveys are usually suspended.
- **Magnetometers**: Proton precession, Overhauser, optically pumped (cesium/potassium vapour), fluxgate (vector).
- **Gradiometer**: Two sensors measuring field difference; suppresses diurnal and enhances shallow sources.
- **Magnetic susceptibility (k or χ)**: Dimensionless measure of induced magnetization (SI units); measured with a handheld meter (e.g. KT-10).
- **Induced / remanent magnetization**: Magnetization parallel to the present field / permanent, acquired in the past; Koenigsberger ratio Q compares them.
- **Dipolar anomaly**: Paired high and low caused by a magnetic body; shape depends on latitude and magnetization direction.
- **Reduction to the pole (RTP)**: Transforms anomalies to appear as if measured at the magnetic pole, placing them above sources; unstable at low latitudes.
- **Derivatives (1VD, horizontal gradient)**: Enhance edges and shallow sources.
- **Analytic signal (total gradient)**: Amplitude of gradients; peaks over source edges, largely independent of magnetization direction.
- **Tilt derivative (tilt angle)**: Ratio of vertical to horizontal derivative; normalizes amplitude to trace contacts.
- **Euler deconvolution**: Automated depth estimation using a structural index (geometry assumption).
- **Werner deconvolution / source parameter imaging / Peters half-slope**: Other depth-estimation methods.
- **Curie temperature / Curie depth**: Temperature (~580 °C for magnetite) above which magnetism is lost / depth where crust reaches it.
- **Heading error / lag**: Directional bias and time offset in moving surveys.
- **Magnetic gradient tensor / UXO detection**: Vector gradients used to locate buried metal and unexploded ordnance.

## DC resistivity

- **Resistivity (ρ, Ω·m) / conductivity (σ, S/m)**: Resistance of a unit volume / its inverse.
- **Ohm's law**: V = IR; current injected through electrodes and potential measured between others.
- **Current electrodes (A, B or C1, C2) / potential electrodes (M, N or P1, P2)**: Transmit / receive pairs.
- **Apparent resistivity (ρa)**: Resistivity of a uniform ground that would give the same measurement: ρa = K × ΔV/I.
- **Geometric factor (K)**: Depends on electrode arrangement and spacing.
- **Arrays**: Wenner, Schlumberger, dipole-dipole, pole-dipole, pole-pole, gradient, multiple-gradient; differ in depth, resolution, signal strength and sensitivity to lateral vs vertical changes.
- **VES (vertical electrical sounding)**: Expanding array at one location giving a 1D layered model.
- **Profiling**: Fixed array moved along a line to map lateral changes.
- **ERT / ERI (electrical resistivity tomography / imaging)**: Multi-electrode 2D/3D surveys inverted to resistivity sections.
- **Pseudosection**: Plot of apparent resistivity versus position and pseudo-depth; not a true depth section.
- **Contact resistance**: Resistance between electrode and ground; reduced with salt water or bentonite; high values add noise.
- **Archie's law**: Bulk resistivity relates to pore-water resistivity, porosity (cementation exponent m) and saturation (exponent n).
- **Formation factor**: Ratio of rock resistivity to pore-water resistivity in clean rock.
- **Equivalence and suppression**: Different layer models fitting the data equally / thin layers that cannot be resolved.
- **Typical resistivities**: Clay and saline water low (1–100 Ω·m), sand and gravel moderate to high, permafrost and fresh crystalline rock high (>1000 Ω·m), massive sulphide and graphite very low.
- **Capacitively coupled resistivity (CCR)**: Towed system using capacitive coupling rather than galvanic electrodes, useful on frozen ground and pavement.

## Induced polarization (IP)

- **Induced polarization**: Capacitor-like build-up of charge in the ground under current flow; strong over disseminated metallic minerals and some clays.
- **Electrode (membrane) polarization**: Metallic polarization at mineral grains / ion-blocking effects at clay–pore throats.
- **Time-domain IP (TDIP)**: Measures the decaying voltage after current switch-off; reported as **chargeability (M)** in mV/V or ms.
- **Frequency-domain IP (FDIP)**: Measures change of resistivity with frequency; **percent frequency effect (PFE)** and **phase angle (mrad)**.
- **Metal factor**: Chargeability or PFE normalized by resistivity.
- **Spectral IP (SIP) / Cole–Cole model**: Broadband measurement fitted by parameters (chargeability, time constant τ, exponent c) to discriminate sources.
- **Decay curve / windows**: Voltage decay sampled in time gates after switch-off.
- **Duty cycle / on-time / off-time**: Transmitter waveform timing (e.g. 2 s on, 2 s off).
- **EM coupling**: Inductive interference from wires that contaminates IP, worse at long dipoles and high conductivities.
- **Disseminated sulphide**: Classic IP target (porphyry copper, gold-bearing pyrite zones).
- **Distributed array / 3D IP**: Many independent receivers recording multiple transmitter locations for 3D inversion (e.g. DCIP surveys).

## Electromagnetic (EM) methods

- **Electromagnetic induction**: A time-varying primary field induces eddy currents in conductors, which create a measurable secondary field.
- **Primary / secondary field**: Transmitted field / field from induced currents.
- **Frequency-domain EM (FDEM)**: Continuous sinusoidal transmitter; measures in-phase (real) and quadrature (out-of-phase, imaginary) response.
- **In-phase / quadrature ratio**: High in-phase relative to quadrature indicates a good conductor.
- **Time-domain EM (TDEM, TEM)**: Current switched off and the decaying secondary field measured in time gates; deep, good for conductive targets.
- **Off-time / on-time / time gates / channels**: Measurement after / during transmission / time windows of the decay.
- **Decay constant (τ, tau)**: Exponential decay time of a conductor's response; longer tau means better conductor.
- **Conductance (S, siemens)**: Conductivity × thickness for a thin sheet conductor.
- **Conductivity-thickness product**: Same as conductance, used in plate modelling.
- **Skin depth**: Depth at which EM amplitude falls to 1/e: δ ≈ 503 √(ρ/f) metres.
- **Loop configurations**: Fixed-loop (large transmitter loop, roving receiver), moving-loop (in-loop, coincident loop, slingram), central-loop soundings.
- **Horizontal-loop EM (HLEM, MaxMin)**: Two-person coplanar coil system with fixed separation.
- **Ground conductivity meters (EM31, EM34, EM38, CMD)**: Small-coil FDEM instruments reading apparent conductivity in mS/m at low induction number.
- **Coil orientations**: Horizontal coplanar (HCP, vertical dipole) and vertical coplanar (VCP, horizontal dipole); different depth sensitivity.
- **Borehole EM (BHEM)**: Receiver probe down a drill hole to find off-hole conductors.
- **Airborne EM (AEM)**: Helicopter or fixed-wing systems (e.g. VTEM, HeliTEM, SkyTEM, ZTEM, frequency-domain DIGHEM-type).
- **Plate modelling (Maxwell)**: Representing conductors as thin rectangular plates to fit TDEM data.
- **VLF (very low frequency)**: Uses military navigation transmitters (15–30 kHz); maps steep near-surface conductors; Fraser filter and Karous-Hjelt filter aid interpretation.
- **Superparamagnetic (SPM) effect / IP effect in TEM**: Distortions of late-time decay from fine magnetic grains or polarizable ground.
- **Overburden response**: Conductive clay or till masking deeper targets, common in Canada.
- **Formation conductors vs bedrock conductors**: Broad layered responses versus discrete plate-like targets (graphite or sulphide).
- **Conductor types**: Massive sulphide, graphite, saline groundwater, clay, metal infrastructure.

## Magnetotellurics (MT)

- **Magnetotellurics**: Passive method using natural EM field variations to map resistivity from tens of metres to hundreds of kilometres.
- **AMT / broadband MT / long-period MT**: Audio-frequency (shallow), broadband, and long-period (lithospheric) variants.
- **CSAMT**: Controlled-source AMT using a grounded dipole transmitter for stronger signal.
- **Impedance tensor**: Ratio of electric to magnetic fields at each frequency.
- **Apparent resistivity and phase curves**: Main MT sounding products.
- **TE / TM modes**: Electric field parallel / perpendicular to geoelectric strike.
- **Tipper**: Ratio of vertical to horizontal magnetic field; indicates lateral conductors.
- **Remote reference**: Distant synchronous station used to reduce noise.
- **Static shift**: Frequency-independent shift of apparent resistivity caused by small near-surface heterogeneity.
- **Phase tensor / dimensionality analysis**: Tools for checking 1D/2D/3D behaviour and strike.

## Ground-penetrating radar (GPR)

- **GPR**: Transmits high-frequency radio pulses (~10 MHz–2.6 GHz) and records reflections from changes in dielectric permittivity.
- **Relative dielectric permittivity (εr, dielectric constant)**: Air 1, dry sand 3–5, ice ~3–4, water ~81; controls radar velocity.
- **Radar velocity**: v ≈ c/√εr (c ≈ 0.3 m/ns); measured with CMP surveys or hyperbola fitting.
- **Hyperbola**: Diffraction shape from point targets (pipes, boulders); fitting gives velocity.
- **Antenna frequency trade-off**: Low frequency penetrates deeper with lower resolution; high frequency resolves finer detail but is shallow.
- **Attenuation**: Signal loss, high in conductive ground (clays, saline water); limits depth.
- **Shielded / unshielded antennas**: Reduce / allow above-ground reflections.
- **Time-zero correction / dewow / gain / migration**: Standard GPR processing steps.
- **Common-offset profile / CMP / WARR**: Typical profiling mode / velocity-analysis acquisition modes.
- **Applications**: Utility locating, ice thickness, permafrost and active layer, bedrock depth, stratigraphy, concrete scanning.

## Radiometrics (gamma-ray spectrometry)

- **Gamma-ray spectrometry**: Measures natural gamma radiation from potassium-40 and the uranium and thorium decay series.
- **K / eU / eTh**: Potassium (%), equivalent uranium (ppm), equivalent thorium (ppm); "equivalent" because U and Th are inferred from daughter isotopes (Bi-214, Tl-208).
- **Energy windows**: Spectral windows centred on 1.46 MeV (K), 1.76 MeV (U), 2.61 MeV (Th), plus total count.
- **Ternary image**: RGB map of K, eTh, eU used for lithological mapping.
- **Ratios (eU/eTh, eTh/K)**: Highlight alteration (e.g. potassic) and uranium enrichment.
- **Stripping ratios / background / radon correction**: Corrections for spectral overlap, cosmic and aircraft background, and atmospheric radon.
- **Detector crystal (NaI, BGO, CsI)**: Scintillation detector volume controls sensitivity.
- **Dose rate**: Air absorbed dose (nGy/h) computed from concentrations.

## Borehole geophysics & well logging

- **Wireline log**: Continuous downhole measurement recorded against depth.
- **Natural gamma (GR) / spectral gamma**: Radioactivity; shales and K-rich rocks are high.
- **Spontaneous potential (SP)**: Natural voltage from fluid contrasts; identifies permeable beds.
- **Resistivity logs**: Normal, focused (laterolog), induction (conductivity), micro-resistivity.
- **Density log (gamma–gamma)**: Bulk density from Compton scattering; gives porosity.
- **Neutron log**: Hydrogen index, mainly pore water and clay water; neutron–density crossover flags gas.
- **Sonic (acoustic) log / full-waveform sonic**: P (and S) slowness, used for porosity, synthetic seismograms and rock mechanics.
- **Caliper**: Borehole diameter; flags washouts that degrade other logs.
- **Acoustic televiewer (ATV) / optical televiewer (OTV)**: Oriented 360° borehole wall images to measure fractures and bedding.
- **Magnetic susceptibility log / IP log / temperature log / fluid conductivity / flowmeter**: Specialist logs for mining and hydrogeology.
- **Deviation survey**: Borehole inclination and azimuth.
- **Petrophysics**: Converting logs to porosity, saturation, lithology and permeability.

## Modelling & inversion

- **Forward modelling**: Calculating the response of an assumed Earth model.
- **Inversion**: Finding a model whose computed response fits the observed data.
- **Non-uniqueness**: Many models can fit the same data; constraints and prior information are needed.
- **Objective function**: Data misfit plus regularization (model norm) term weighted by a trade-off parameter.
- **Regularization / smoothness constraint**: Penalizing roughness or departure from a reference model to stabilize inversion.
- **Data misfit / chi-squared / RMS error**: Measures of fit, ideally matching the estimated noise level.
- **Occam inversion**: Seeks the smoothest model that fits the data to a target misfit.
- **L1 / L2 norms**: Sparse/blocky versus smooth solutions.
- **Depth weighting**: Counteracts concentration of potential-field models near the surface.
- **Joint inversion / cooperative inversion**: Inverting several data types together, linked by structure or petrophysics.
- **Constrained inversion**: Incorporates drill hole, geologic or physical-property constraints.
- **Sensitivity (Jacobian)**: Change in data with respect to model parameters.
- **Mesh / cell size / padding cells**: Discretization of the model; padding extends it to avoid edge effects.
- **Voxel model / UBC-GIF style inversion**: 3D cell models from gravity, magnetic, DC/IP and EM inversion codes (e.g. UBC-GIF codes, SimPEG, Res2DInv, Geosoft VOXI).
- **Model appraisal**: DOI index, resolution, uncertainty estimation, and testing alternative models.

## Physical properties of rocks

- **Density (g/cm³)**: Sediments ~1.6–2.4, granite ~2.65, basalt/gabbro ~2.9–3.0, massive sulphide >4, ice ~0.92.
- **Magnetic susceptibility (SI)**: Mostly controlled by magnetite content; sedimentary rocks low, mafic/ultramafic often high.
- **Electrical resistivity**: Controlled by porosity, pore fluid salinity, saturation, clay, temperature, and connected metallic minerals.
- **Seismic velocity**: Increases with compaction, cementation, saturation (for P), and decreasing fracturing.
- **Chargeability**: Disseminated sulphides and graphite highest; clays moderate.
- **Dielectric permittivity**: Dominated by water content.
- **Radioactivity**: Felsic rocks and shales higher; mafic rocks and quartzites low.
- **Petrophysical database**: Measured properties from samples, used to constrain interpretation (e.g. GSC compilations).

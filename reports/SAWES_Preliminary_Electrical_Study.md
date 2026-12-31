# SAWES Preliminary Electrical Study

**Document:** SAWES-RP-E-001 | **Revision:** 0.2 | **Date:** 30 December 2026 | **Status:** Preliminary hypothetical portfolio study; no construction use

## Executive summary

SAWES studies a small hypothetical remote wellsite cluster with three pads and a compact central utility/control building. The preliminary architecture is a 30 kV source equivalent, a 250 kVA 30/6.6 kV transformer and a radial 6.6 kV system feeding three 63 kVA pad transformers and one 100 kVA central transformer. It uses 400/230 V, 50 Hz low-voltage distribution. No large artificial-lift, process-compression or processing loads are included.

The explicit load schedule produces 144.31 kW, 65.64 kvar and 158.54 kVA running demand (PF 0.910). At nominal 400 V load arithmetic the assumed 250 kVA transformer is loaded to 63.4%, each 63 kVA pad transformer to 56.9%, and the central 100 kVA transformer to 51.0%. The iterative constant-PQ solution raises solved-current loading to 67.0% main, 60.2% at the pads and 53.8% central. A balanced constant-PQ backward/forward sweep estimates 378.2–379.1 V at LV boards for nominal source and assumed impedances. The equivalent-network fault screen gives approximately 0.359 kA three-phase at the 6.6 kV bus and 1.373–1.917 kA at LV boards. These are screening values, not equipment ratings or protection settings.

These values are model results, not confirmed site characteristics. The legal Saharan equipment design temperature is taken as 55°C for equipment within the relevant scope of Executive Decree 21-261. Cable ampacity, motor-starting performance, short-circuit protection and earthing need additional site/vendor information before a real design could be finalized.

## 1. Scenario and boundaries

Three remote production pads, each assumed to host three wellheads, are connected to one small central control/utility building. A well is a subsurface borehole and its wellhead/completion interface. A pad groups several wellheads and their local services. A production facility may add gathering and process equipment; a central processing facility may add separation, compression, treatment and export. SAWES is not a process facility design.

The scenario distinguishes individual wells, a multiwell pad and a processing facility; no actual operator electrical configuration is claimed or assumed.

## 2. Design basis and regulatory context

The proposed nominal distribution level is 6.6 kV, not 5.5 kV. Executive Decree 21-261 Article 50 lists a 5,500 V threshold for electrical equipment, components and electrical accessories within that decree’s scope; this threshold does not establish a preferred nominal network voltage. A 6.6 kV candidate makes the MV equipment class relevant while providing a plausible industrial distribution option. An 11 kV alternative could reduce current and losses, but source availability, switchgear/cable cost and operator standard are unknown. 400 V distribution over kilometre routes was rejected because current and voltage drop would be much higher.

The official Journal text states the decree’s purpose in Article 1 and defines electrical equipment in Article 2. Article 50 gives the voltage threshold and other named equipment categories. Article 53 sets 55°C design temperature for electrical equipment and cathodic-protection systems intended for Saharan climate. Article 54 requires short-circuit current to be considered, and Article 55 requires hazardous-area classification to be considered and equipment in classified areas to be certified for explosive atmospheres. Project-specific applicability, documentation and approval duties must be confirmed with the operator and ARH for any actual installation.

The 30 kV source is represented by 250 MVA three-phase fault level and X/R=10, both hypothetical. Local transformer impedances and losses are also assumptions, not vendor data. Route lengths are 0.15 km central and 0.8, 1.4 and 2.0 km to the pads.

## 3. Electrical load assessment

The model’s motor ratings are shaft output. Motor electrical input is calculated as:

**Pₑₗ = Pₛₕ / η**

For each load, reactive and apparent power are calculated as:

**Q = P × tan(cos⁻¹(PF))**

**S = √(P² + Q²)**

Here Pₛₕ is shaft output in kW, η is motor efficiency as a ratio, Pₑₗ and P are electrical active power in kW, Q is reactive power in kvar, S is apparent power in kVA, and PF is power factor as a ratio. Duty/standby sets count both units in connected load but one operating unit in the running case. Socket demand factors are explicit at 0.30; pad wellhead controls use an aggregate 0.70 assumption.

| Area | Connected load kW | Running P kW | Running Q kvar | Running S kVA | PF |
|---|---:|---:|---:|---:|---:|
| Central building | 79.38 | 45.79 | 22.45 | 51.00 | 0.898 |
| Each well pad | 56.48 | 32.84 | 14.40 | 35.86 | 0.916 |
| Total | 248.83 | 144.31 | 65.64 | 158.54 | 0.910 |

The model aggregates single-phase 230 V consumers as balanced three-phase equivalents. A real LV board requires phase allocation, neutral loading and harmonic checks. Loads such as ESPs and large compressors are excluded because no well completion or process basis supports them.

## 4. Supply architecture and equipment

The single-line is: hypothetical 30 kV source → 30/6.6 kV 250 kVA transformer → 6.6 kV radial switchboard → four feeders → three 6.6/0.4 kV pad transformers rated 63 kVA each, plus one 6.6/0.4 kV central transformer rated 100 kVA → LV switchboards → final consumers.

At nominal 400 V load arithmetic the 250 kVA main transformer carries 158.54 kVA (63.4%), leaving 91.46 kVA of nameplate margin. The iterative solved-current loadings are 67.0% main, 60.2% per pad transformer and 53.8% central. These do not prove motor-starting or contingency capability. The nominal area loads are 35.86 kVA per pad and 51.00 kVA central. The larger central unit is retained because a first-pass DOL start screen for the 15 kW central HVAC motor reaches 137.3 kVA at the local transformer; a 3× current-limited start screen reduces this to 81.9 kVA (81.9% of the 100 kVA unit). This is not a transient thermal certification.

Assumed transformer data: main uk=6%, P0=0.65 kW, Pk=3.25 kW; pad units uk=4%, P0=0.18 kW, Pk=1.15 kW; central unit uk=4%, P0=0.27 kW, Pk=1.75 kW. Dyn11 is a provisional vector group for the main transformer (delta 30 kV, grounded-wye 6.6 kV neutral through NER) and local transformers (delta MV, grounded-wye LV). Actual vector-group compatibility must be confirmed. At the converged constant-PQ solved currents, estimated local-transformer losses are 2.566 kW and main-transformer loss is 2.109 kW, totalling 4.675 kW. These are placeholder values and require supplier guarantees.

## 5. Cable sizing and voltage

### MV feeders

The screening choice is 3-core 35 mm² copper XLPE, 6/10(12) kV class, one feeder per area. The official Prysmian manufacturer sheet for a screened, unarmoured 6.35/11 kV cable gives 35 mm² values R20 DC 0.524 Ω/km, R90 AC 0.668 Ω/km, X 0.125 Ω/km, and 5.0 kA conductor withstand for 1 s. Published continuous-current values depend on installation: 165 A buried, 145 A single-way duct and 160 A free air. The SAWES model uses 0.668/0.125 Ω/km. Modeled MV currents are about 3.2 A per pad feeder and 4.5 A central. Exact cable construction and site corrections remain unverified.

### LV feeders

The candidate is 4-core 50 mm² copper XLPE/PVC, with a separately sized protective conductor. Nexans publishes 153 A buried at 20°C ground, soil thermal resistivity 2.5 K·m/W and burial depth 0.7 m, and maximum DC conductor resistance 0.387 Ω/km at 20°C. The model corrects this resistance to approximately 0.494 Ω/km at 90°C using copper's temperature coefficient; this is a DC temperature correction, not manufacturer AC R90. A simple sensitivity factor `I = I20 √((90 − Tsoil)/(90 − 20))` gives 108.19 A at an assumed 55°C soil temperature. This is a preliminary temperature-corrected screening result based on the 153 A manufacturer reference, not a complete IEC 60287 ampacity calculation or a cable compliance finding. It carries forward the reference installation geometry and soil thermal resistivity and does not calculate actual effects of burial depth, duct/trench geometry, thermal backfill, spacing, grouping or adjacent circuits, number of loaded conductors, route configuration, or exact cable construction. Actual soil temperature and thermal resistivity are also unknown; the decree’s 55°C equipment design temperature does not establish either soil value. Nominal load currents are 51.76 A at pads and 73.61 A central; solved constant-PQ currents rise to 54.7 A and 77.7 A at the calculated LV buses. A site-specific manufacturer/IEC 60287 assessment remains open.

For a conditional LV conductor short-circuit screen, `I = kS/√t` with illustrative copper/XLPE factor `k=143 A√s/mm²`, 50 mm² and 1 s gives 7.15 kA, above the 1.373 kA far-pad bolted fault screen. A 25 mm² copper PE gives 3.575 kA/1 s with the same conditional k. Actual material, insulation and initial/final temperatures must be checked. At the far-pad fault level, the equivalent adiabatic time is about 6.8 s; this is not a proposed clearing time and cannot replace device curve verification. The MV catalogue gives 5.0 kA for 1 s for a 35 mm² conductor, above the 0.359 kA 6.6 kV bus screen, subject to confirming exact product and clearing.

### Voltage profile

The cable drop approximation is `ΔV ≈ √3 I L (R cosφ + X sinφ)`. The far pad’s 2.0 km 6.6 kV feeder drops about 7.2 V (0.11%). The 80 m LV cable drops about 3.47 V (0.87%) at nominal voltage using the R90 screen. The first-order summed regulation is about 379.9 V at PAD-03. The iterative constant-PQ solution gives the following LV bus results relative to nominal 400 V:

| Area | Calculated LV bus V | Deviation from 400 V | Deviation % |
|---|---:|---:|---:|
| PAD-01 | 378.48 | −21.52 | −5.38% |
| PAD-02 | 378.34 | −21.66 | −5.42% |
| PAD-03 | 378.19 | −21.81 | −5.45% |
| CENTRAL | 379.10 | −20.90 | −5.22% |

These are calculated balanced constant-PQ results for a nominal source and assumed impedances. The 400 V reference comes from the provisional LV nominal-voltage basis in the Design Basis and Assumptions Register A-002. No project-specific permitted voltage-deviation criterion or operator/contractual voltage band was supplied or adopted. Therefore these results quantify deviation only; compliance is not determined. Actual source range and operator criteria are required for an acceptance conclusion.

## 6. Losses and load flow

The model includes a balanced positive-sequence backward/forward sweep using constant-PQ loads and series source, transformer and cable impedances. It converges in nine iterations at a 1e-10 pu voltage tolerance. It omits transformer shunt branches, taps, load voltage dependence, phase imbalance, harmonics and dynamic controls. Cable active losses use `3 I² R L`; transformer losses use assumed P0 plus Pk times squared loading. Using converged branch currents, estimated MV feeder loss is 0.099 kW, LV feeder loss is 1.600 kW, local transformer loss is 2.566 kW and main transformer loss is 2.109 kW. Total modeled losses are 6.374 kW (about 4.42% of load input). This estimate does not include all no-load/auxiliary or reactive-loss detail.

A separate first-order R/X regulation calculation remains in the workbook as a transparent cross-check. The iterative and first-order values are not expected to match exactly because the iterative model updates current for constant-PQ loads at reduced bus voltage.

## 7. Short-circuit study

For the source equivalent, `|Zsource| = VLL² / Ssc`. A 250 MVA three-phase source at 30 kV corresponds to 4.81 kA at the source boundary. The 6.6 kV source equivalent and transformer series impedances are summed as complex values. The resulting provisional 6.6 kV bus three-phase fault screen is 0.359 kA. At LV boards it varies from 1.373 kA at the farthest pad to 1.917 kA central because source, feeder and transformer impedances differ.

This is a simplified three-phase bolted fault screen. It does not establish maximum/minimum duty, asymmetrical peak, motor contribution, phase-to-phase/earth faults, arc energy or device interrupting ratings. The NER's 10 A is only its assumed resistive component. Its nominal resistance is `R = (6.6 kV/√3)/10 A = 381 Ω`. Prysmian's cable charging data, scaled to 6.6 kV and 4.35 km aggregate MV cable, estimates about 3.61 A capacitive earth-fault current. The simple vector magnitude is approximately 10.63 A before transformer and switchgear capacitance. NER resistive thermal power at 10 A is 38.1 kW; energy for an illustrative 10 s is 381 kJ. The resistor's rated duty and protection duration are not selected.


## 8. Protection and motor philosophy

Use protection zones around the 30/6.6 kV transformer, 6.6 kV bus and outgoing feeders, local transformers and LV boards, and individual motor circuits. Candidate functions include MV phase overcurrent and sensitive earth-fault protection, transformer temperature/pressure protection as appropriate to construction, LV short-circuit/overload/earth-fault protection, and motor overload, short-circuit, phase-loss and locked-rotor protection. The MV switchgear class and interrupting duty must exceed the utility-confirmed maximum fault; LV devices must exceed calculated board duty. No relay setting or selectivity claim is made without CT data, device curves, earthing data and time-current studies.

The explicit motor-start screen assumes DOL current 6× FLA, controlled start 3× FLA and starting PF 0.30. For a pad’s 5.5 kW compressor, the DOL case reaches 66.35 kVA at the 63 kVA local transformer (105.3%); a 3× current-limited case reaches 45.93 kVA (72.9%). For the 15 kW central HVAC motor, DOL reaches 137.28 kVA at the 100 kVA central transformer (137.3%); the 3× case reaches 81.91 kVA (81.9%). The corresponding main-transformer loading screens are 92.4% for central DOL and 72.9% with the controlled start. Extending the same constant-PQ surrogate into the radial flow gives a central LV bus of about 345 V for central DOL and 366 V for the 3× case; for one pad compressor, its local bus is about 361 V DOL and 372 V at 3×. These are only voltage-sensitivity screens: the fixed-PQ start approximation is not a motor equivalent circuit, and real current/torque vary with voltage. The model carries a soft-starter/current-limit concept for further study, not a selection. Actual locked-rotor current, torque, inertia, start time, starter curve, process sequence and dynamic voltage recovery need manufacturer data and a motor-start study.

## 9. Earthing, hazardous areas, reliability

The concept uses a 6.6 kV neutral earthing resistor limiting earth-fault current to 10 A. Its nominal resistance is `R = (6.6 kV/√3)/10 A = 381 Ω`; voltage, duty, energy rating and monitoring remain unselected. A separate LV 400/230 V grounded-neutral system with TN-S candidate bonding downstream is assumed. Bond transformer tanks, switchgear, cable screens and exposed conductive parts. Protective conductor size, NER/earth-grid interfaces, step/touch voltage and electrode resistance cannot be verified without soil resistivity, geometry, fault duration and operator criteria.

No hazardous-area zone is assigned. A formal study must locate release sources and ventilation, establish zone extent, gas group and temperature class, then select certified equipment and installation methods. IEC 60079-10-1 provides the area-classification framework; it does not let this study invent a zone.

| Failure item | Likely consequence | Detection / response concept | Residual issue |
|---|---|---|---|
| Upstream source or main transformer | All pads and central loads lost | Source/transformer protection, alarms and operating response | Single source; no backup generation or alternate incomer justified yet |
| One MV radial feeder or its cable | One pad/building lost | Feeder overcurrent/earth-fault trip, indication and fault location | No alternate path; repair time and process consequence unknown |
| One local transformer | Served LV area lost | MV/LV protection and transformer temperature monitoring | No spare transformer or bypass scheme selected |
| LV board or motor feeder fault | Local loads lost; possible unsafe process impact | Selective LV protection, motor protection and ESD interface | Device curves, minimum fault current and process safe state unavailable |
| UPS failure or depleted battery | Control/telecom ride-through lost | UPS alarms, battery tests and periodic replacement | UPS autonomy and safety load definition incomplete |

The central control and essential instrumentation loads have a provisional UPS input allowance; UPS output rating/autonomy and safe-shutdown demand are not designed. Emergency generation is excluded until critical loads, process safe-state behavior and autonomy requirements are defined. Maintenance should include thermography, relay secondary injection, transformer condition checks, cable/sheath inspection, earthing continuity, UPS battery checks and environmental seal inspection.

### Earthing, hazardous areas and reliability detail

A 400/230 V TN-S arrangement is a candidate only. The 6.6 kV NER is a high-resistance earthing concept; verify its relay sensitivity, cable-screen bonding, transformer neutral insulation, transient overvoltage behavior and grounding interfaces. A notional 25 mm² copper PE satisfies the simplified IEC 60364 adiabatic relation for a 1.917 kA calculated LV bus fault at about 2.8 s (using k=143), but the actual clearing time, fault-current path, conductor material/temperature and regulatory minimum cross-section are unknown. No protective conductor is released for construction.

Illustrative ground-potential rise `GPR = If × Rg` using the estimated 10.63 A MV earth-fault magnitude gives 10.6, 21.3, 53.2 and 106.3 V for 1, 2, 5 and 10 Ω grid resistance. GPR alone does not prove touch/step safety; current split, surface layer, grid geometry, fault duration and soil layering are needed. Site Wenner tests and an IEC 60364/utility-accepted earthing design are required.

No hazardous-area zone, gas group or temperature class is assigned. Exact Ex equipment needs process composition, release sources/rates, ventilation, area drawings, ambient 55°C suitability and operator dossier. IEC 60079-10-1 supports classification; IEC 60079-14 covers design/selection/installation/initial inspection and IEC 60079-17 covers inspection/maintenance. A classification study and inspection plan remain open.

Reliability is qualitative because no failure-rate, repair-time, availability target or process consequence data exists. The radial source, main transformer, each MV feeder and each local transformer are single points of failure. Controls have a 5 kW UPS input allowance only; battery autonomy and safe-shutdown load are undefined. No generator or redundant feeder is selected. Maintenance concepts include relay injection, thermography, transformer condition checks, cable and screen inspection, earth continuity, UPS battery tests and enclosure/seal checks.

## 10. Main limitations and next verification

The study has no site survey, utility data, process design, motor datasheets, cable routes, manufacturer guarantees, soil data, hazardous-area dossier, operator standards or verified protection curves. Consequently, it does not prove cable ampacity, exact transformer selection, protection selectivity, earthing safety, hazardous-area compliance, motor-start acceptance or availability. Those are the next engineering tasks before any real project use.


## References

1. JORADP, Executive Decree 21-261, Journal officiel No. 49 (2021), Arts. 1, 2, 50, 53–55. [Official PDF](https://joradp.dz/FTP/jo-francais/2021/F2021049.pdf).
2. IEC 61936-1:2021, power installations above 1 kV AC. [Catalogue](https://webstore.iec.ch/en/publication/69750).
3. IEC 60909-0:2016, short-circuit current calculation. [Catalogue](https://webstore.iec.ch/en/publication/24100).
4. IEC 60287-1-1:2023, cable current rating and losses; IEC 60502-2:2014+AMD1:2024, MV cable product requirements. [60287](https://webstore.iec.ch/en/publication/68118), [60502-2](https://webstore.iec.ch/en/publication/95394).
5. IEC 60079-10-1:2020, area classification; IEC 60079-14:2024, installation; IEC 60079-17:2023, inspection. [10-1](https://webstore.iec.ch/en/publication/63327), [14](https://webstore.iec.ch/en/publication/66049), [17](https://webstore.iec.ch/en/publication/64810).
6. IEC 60364-4-43:2023, overcurrent protection; IEC 60364-5-54:2011+AMD1:2021, earthing/protective conductors. [4-43](https://webstore.iec.ch/en/publication/28432), [5-54](https://webstore.iec.ch/en/publication/68865).
7. IEC 62305-2:2024, lightning risk management; IEC 61439-1:2020, LV assembly general rules; IEC 60947-2:2024, LV breakers. [62305](https://webstore.iec.ch/en/publication/28137), [61439](https://webstore.iec.ch/en/publication/32338), [60947](https://webstore.iec.ch/en/publication/66277).
8. Prysmian, *Copper 6.35/11 kV three-core screened cable*, [manufacturer PDF](https://nz.prysmian.com/sites/nz.prysmian.com/files/media/documents/copper-6-3511-kv-three-core-light-duty-screened-unarmoured.pdf).
9. Nexans, *4x50 mm² IEC LV cable product page*, [product data](https://www.nexans.ae/en/products/Energy-Cables/Infrastructure/Low-Voltage-Cables--%28IEC-Standards%29/IEC-LV%2C-XL26313/product~24050BXZOUB09BD0~.html).

IEC references here establish public catalogue scope only. Detailed normative text and clause-by-clause compliance were not reviewed.

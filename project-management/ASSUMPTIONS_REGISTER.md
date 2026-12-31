# Assumptions Register

| ID | Assumption | Value/status | Reason | Sensitivity / verification |
|---|---|---|---|---|
| A-001 | Frequency | 50 Hz, provisional | Study basis | Low impact on basic demand; verify operator/interface |
| A-002 | LV voltage | 400/230 V, 3-phase, 4-wire, provisional | Nominal-voltage reference only; no project-specific permitted deviation or acceptance band is defined | Obtain operator/contractual voltage criterion and source range before any compliance conclusion |
| A-003 | MV voltage | 6.6 kV, provisional | Candidate industrial distribution level | Compare 11 kV and 5.5 kV; verify source/equipment availability |
| A-004 | Upstream system | 30 kV source equivalent | Defines study boundary | Fault level and X/R strongly affect fault duty; hypothetical pending data |
| A-005 | Design ambient for applicable Saharan electrical equipment | 55°C | Executive Decree 21-261 Article 53 expressly gives 55°C for electrical equipment and cathodic-protection systems intended for Saharan climate | Mandatory basis for equipment within the decree scope; confirm site/operator requirements and manufacturer ratings. Ambient soil/cable thermal model is separate and needs site data. |
| A-006 | Pad electrical loads | Small conventional wellsite, no ESP | Avoid unsupported process loads | High; process and well completion data absent |
| A-007 | Soil thermal resistivity/resistivity | Not yet fixed | No geotechnical data | Cable burial and earthing cannot be finalized until measured |
| A-008 | Hazardous-area zone | Not assigned | Classification needs process release data and formal study | No area-classified equipment selection may be claimed |
| A-009 | Upstream 3-phase fault level / X/R | 250 MVA / 10 at 30 kV | Defines equivalent source for screening | Very high impact on switchgear duty; replace with utility data |
| A-010 | Main transformer impedance/losses | 250 kVA, uk 6%, P0 0.65 kW, Pk 3.25 kW | Typical engineering placeholder only | High impact on fault, voltage and loss results; replace with vendor guaranteed data |
| A-011 | Pad/central transformer impedance/losses | 63 kVA, uk 4%, P0 0.18 kW, Pk 1.15 kW | Placeholder for preliminary comparison | High impact; replace with vendor data |
| A-012 | Load power factors / motor efficiencies | Per row in `05_Python/sawes/data.py` | Representative screening assumptions, not motor datasheets | Medium/high; motor list and actual nameplates needed |
| A-013 | Route lengths | MV 0.15 to 2.0 km; LV 60 to 80 m | Illustrative only | High for voltage and losses; survey required |
| A-014 | MV ampacity reference | 35 mm²; 145 A single-way duct reference, no site correction applied | Prysmian catalogue table; exact thermal conditions remain open | Soil/duct/grouping/temperature correction may change rating; do not use as final ampacity |
| A-015 | LV ampacity reference and screening | Nexans 4x50 mm²: 153 A buried at ground 20°C, soil thermal resistivity 2.5 K·m/W and 0.7 m depth; sensitivity 108.19 A at assumed 55°C soil | Manufacturer reference plus square-root thermal-difference screen | Not IEC 60287 or final cable rating; actual soil, route, grouping and product configuration required |
| A-016 | 6.6 kV neutral grounding | NER limits earth fault to 10 A | Conceptual protection/grounding arrangement | Fault transient, capacitive charging, relay coordination and regulatory requirements need review |
| A-017 | Motor-start screen | DOL = 6× FLA; controlled start = 3× FLA; start PF=0.30 | First-pass comparison only | High sensitivity; actual locked-rotor current, torque, inertia, start time and starter configuration required |
| A-018 | LV cable short-circuit adiabatic coefficient | k=143 A√s/mm², 1 s screen | Illustrative copper/XLPE coefficient only | Verify conductor material, insulation temperature limits, installation and protective clearing time against the selected cable/standard |

| A-019 | MV cable impedance | 35 mm²: R90 AC 0.668 Ω/km, X 0.125 Ω/km | Prysmian official sheet, one screened unarmoured product | Confirm exact construction and route correction |
| A-020 | LV cable properties | Nexans 4x50, 153 A buried reference; R20 DC 0.387 Ω/km; model R90≈0.4935 Ω/km | Manufacturer reference and copper temperature correction | R90 is not vendor AC value; actual ampacity and install corrections open |
| A-021 | Soil ampacity sensitivity | 20,30,40,50,55°C scenarios using square-root thermal-difference screen | Sensitivity only | Soil temperature/resistivity/geometry unknown; not an IEC 60287 final rating |
| A-022 | MV cable charging | 0.231 μF/km and 0.461 A/phase/km at 6.35 kV cable rating | Prysmian sheet; scaled to 6.6 kV for 4.35 km | Other cable/transformer/switchgear capacitance excluded |
| A-023 | Motor start model | DOL 6× FLA and controlled 3× FLA, PF 0.30, constant-PQ surrogate | Scenario comparison only | Not dynamic motor acceleration, torque or recovery study |
| A-024 | Independent radial voltage check | Alternate fixed-point implementation, compared within 0.005 V | QA independent check | Same engineering assumptions remain; not independent site data |

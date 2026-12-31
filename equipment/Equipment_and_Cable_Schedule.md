# SAWES Equipment and Cable Schedule — Screening Register

**Status:** hypothetical preliminary candidate schedule; no procurement release or construction selection.

| Tag / service | Candidate basis | Calculated duty / screen | Product standard or evidence | Selection status / open inputs |
|---|---|---|---|---|
| T-01 main transformer | 30/6.6 kV, 250 kVA, Dyn11, uk 6% | 158.54 kVA nominal (63.4%); 67.0% solved-current; DOL central start screen 92.4% | IEC 60076-1; IEC 60076-7 relevant to oil-filled loading | Rating/insulation, vector group, cooling, losses, ambient, taps, fault withstand and guaranteed data unverified |
| T-PAD-01/02/03 | 6.6/0.4 kV, 63 kVA, Dyn11, uk 4% | Each 35.86 kVA nominal (56.9%); 60.2% solved-current; modeled 3× start 72.9%, DOL 105.3% | IEC 60076 family | 55°C class and actual motor-start performance to be confirmed |
| T-CENTRAL | 6.6/0.4 kV, 100 kVA, Dyn11, uk 4% | 51.00 kVA nominal (51.0%); 53.8% solved-current; modeled 3× start 81.9%, DOL 137.3% | IEC 60076 family | Selection is provisional; verify inrush, starting, load growth and supplier data |
| MV-01/02/03 | 3-core 35 mm² Cu XLPE screened MV candidate, route lengths 0.8/1.4/2.0 km | Approx. 3.2 A each; bus 3φ fault 0.359 kA; reference cable 5 kA/1s conductor withstand | IEC 60502-2; Prysmian source S-014 | Exact cable build/armour/screen, route installation, ampacity correction, screen bonding and relay clearing open |
| MV-CENTRAL | Same 35 mm² candidate, 0.15 km | Approx. 4.5 A; same upstream fault boundary | IEC 60502-2; Prysmian source S-014 | Same open items as MV feeders |
| LV-PAD-01/02/03 | Candidate 4-core 50 mm² Cu XLPE/PVC plus separately sized PE; 80 m | 51.76 A nominal; 54.7 A solved; 1.373–1.391 kA board fault screen | IEC 60502-1; Nexans S-015 | Ampacity is 153 A only at vendor reference conditions; 108.19 A at assumed 55°C soil is a preliminary temperature-corrected screen, not IEC 60287 or a final rating; confirm actual soil/install geometry, loaded conductors, grouping, neutral and PE |
| LV-CENTRAL | Candidate 4-core 50 mm² Cu XLPE/PVC plus separately sized PE; 60 m | 73.61 A nominal; 77.7 A solved; 1.917 kA board fault screen | IEC 60502-1; Nexans S-015 | Same LV open items; thermal screen margin at assumed soil 55°C ~30.5 A at nominal load |
| MV NER | 10 A resistive component, nominal 381 Ω | 38.1 kW at 10 A; illustrative 381 kJ at 10 s; cable capacitance raises estimated total to 10.63 A | IEC 61936-1 / operator grounding practice | Resistor time rating, neutral CT, protection and system capacitance unselected |
| MV switchgear | 12 kV class candidate metal-enclosed switchgear; feeder breaker each radial | 6.6 kV bus 3φ screen 0.359 kA; utility max/min study absent | IEC 62271-200 | Continuous, short-time/peak, interrupting, internal-arc and environmental ratings not selected |
| LV switchboards / breakers | 400/230 V assembly, candidate IEC 61439 family | Central board 1.917 kA, pad boards ~1.37–1.39 kA 3φ screens | IEC 61439-1 with applicable part; IEC 60947-2 breakers | Exact assembly verification, interrupting duty and discrimination not established |
| Motor feeders/starters | Overload, short-circuit, phase loss, locked rotor; 3× FLA controlled-start concept for large motors | DOL/controlled voltage screens are approximations only | IEC 60947 family / IEC 60034 motor data | Motor list, torque/current curves, starter type and trip settings absent |
| UPS / DC | 5 kW input allowance at central area | Essential load allowance only | Vendor/system study needed | Output rating, autonomy, battery, charger, redundancy and safe-state loads unselected |
| Lightning / surge | Risk assessment and coordinated SPD provision to be studied | No calculated risk result | IEC 62305-2; IEC 60364-5-53 | Site coordinates, structure, line exposure, grounding and equipment withstand absent |

## Cable schedule data rule

The Nexans 153 A and Prysmian installation ratings are reference manufacturer values, not approved SAWES ratings. The 55°C equipment design requirement does not establish soil temperature. The LV R90 value used in calculations is an approximate temperature correction to published DC R20; vendor AC impedance is required for final voltage-drop and loss design.

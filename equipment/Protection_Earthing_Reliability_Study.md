# SAWES Protection, Earthing and Reliability Study

**Document:** SAWES-TE-003 | **Revision:** 0.1 | **Status:** screening philosophy, not a setting or construction package

## Protection zones and functions

| Zone | Candidate protection concept | Coordination evidence required |
|---|---|---|
| 30 kV source / T-01 | upstream utility protection; transformer phase overcurrent/earth fault, winding temperature and pressure functions as applicable to oil construction | utility relay/CT data, transformer damage curves, inrush, grounding and time-current coordination |
| 6.6 kV bus | bus protection or coordinated incomer/feeder scheme based on fault level and required clearing time | max/min source fault, CT saturation, switchgear withstand, arc-risk and operating policy |
| Each MV radial feeder | phase overcurrent and sensitive earth-fault detection compatible with NER and charging current | cable charging, NER tolerance, CT ratio/class, minimum fault current and grading interval |
| Local 6.6/0.4 kV transformer | MV fuse/relay or breaker protection coordinated with transformer inrush and LV device | transformer damage/through-fault curves, actual impedance, tap and LV selectivity |
| LV incomer and branches | overload, short-circuit and earth-fault protection; selective downstream devices | IEC 60947 device curves, minimum and maximum fault currents, cable withstand and disconnection criteria |
| Motors | short-circuit, overload, phase-loss/imbalance, stall/locked rotor and process interlock | nameplate, starts/hour, thermal class, driven-load torque/inertia, starter and process sequence |

No numeric relay or breaker setting is recommended. The calculated three-phase values are preliminary equivalents and do not determine earth-fault pickup, breaking capacity, arc energy or selectivity.

## MV neutral earthing

At 6.6 kV, phase-neutral voltage is 3.811 kV. A 10 A resistive component implies `R = 381.1 Ω`, `P = 38.1 kW`, and 381 kJ for a hypothetical 10 s fault. Manufacturer cable charging data scales to about 3.61 A earth-fault capacitive current for the 4.35 km assumed cable system, so the simplified combined current is 10.63 A. Transformer, switchgear and other cable capacitances are omitted. Confirm NER short-time rating, insulation, neutral CT, alarm/trip, residual voltage and protection sensitivity.

## LV earthing and bonding

TN-S is a provisional concept downstream of local grounded-wye transformers. Bond tanks, switchgear, cable screens and exposed conductive parts; keep neutral and PE separate downstream of the defined source bond. A 25 mm² PE is only an illustrative conductor for the `I=kS/√t` check. At 1.917 kA and k=143, calculated adiabatic withstand time is approximately 3.48 s. Protective device clearing time, phase/PE material, temperature limits, minimum size and fault path have not been verified.

For orientation only, `GPR = If × Rg` using 10.63 A gives 10.6 V at 1 Ω, 21.3 V at 2 Ω, 53.2 V at 5 Ω and 106.3 V at 10 Ω. These values are ground-potential rise only; they do not establish safe touch/step voltage. Required inputs include measured soil resistivity/layers, electrode geometry, current split, surface layer, fault duration and operator criteria.

## Hazardous locations

No Zone 0/1/2, gas group or temperature class is assigned. Classification requires release source/rate, gas composition, ventilation and site layout. Equipment needs certified Ex protection, 55°C ambient suitability and compatible ingress/corrosion ratings where applicable. IEC 60079-10-1 classification, IEC 60079-14 installation/initial inspection and IEC 60079-17 inspection/maintenance are the scope references. No Ex equipment list is released.

## Reliability and maintainability

The radial single-source architecture has single points at source, T-01, each outgoing MV feeder and each local transformer. A feeder outage affects one area; T-01/source outage affects all. No availability target, failure-rate dataset, repair duration or process consequence ranking was supplied, so no numerical availability or FMEA RPN is claimed. The UPS input allowance is not an autonomy design. Generator, ring supply, spare transformer and bypass decisions need process safe-state, restoration and lifecycle data.

Maintenance concepts: MV/LV relay secondary injection and trip checks; thermal inspection; transformer oil/temperature checks as applicable; cable/screen inspection; earthing continuity and grid inspection; UPS alarm and battery-capacity tests; and enclosure sealing/air-filter checks under desert dust/heat.

## Other studies and boundaries

- **Motor starting:** one-at-a-time 6× FLA DOL and 3× FLA controlled-current screening at PF 0.30. Constant-PQ voltage solution is not dynamic motor simulation.
- **Power factor correction:** total running PF is 0.910. No capacitor size selected; confirm load profile, switching, resonance and harmonics first.
- **Harmonics:** UPS, lighting and possible future drives need vendor spectra and network impedance. No THD or filter result can be claimed from the present data.
- **Lightning and surge:** IEC 62305-2 risk assessment and coordinated SPD study need site coordinates, structure, line exposure, grounding and equipment withstand.
- **Generator and DC:** no generation/autonomy criterion or essential load schedule exists. The 5 kW UPS input remains an allowance only.

## Standards scope reference

Primary scope references are IEC 60364-4-43 (overcurrent), IEC 60364-4-41 (shock protection), IEC 60364-5-54 (earthing and protective conductors), IEC 60079-14/-17 (Ex installation/inspection), IEC 62271-200 (MV metal-enclosed switchgear), IEC 61439 (LV assemblies) and IEC 60947-2 (LV circuit breakers). Catalogue scope is not clause-by-clause compliance. See the controlled Source Register.

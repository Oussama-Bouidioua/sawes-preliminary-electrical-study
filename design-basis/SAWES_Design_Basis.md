# SAWES Electrical Design Basis

**Document:** SAWES-DB-E-001, **Revision:** 0.1, **Status:** Preliminary hypothetical study, **Date:** 2026-12-29

## 1. Purpose and status

SAWES is an independent portfolio study of electrical supply to three remote, small well pads and one compact central utility/control building in an illustrative Algerian Sahara setting. It is not a Sonatrach design, existing facility, approved installation, or construction-ready package. It demonstrates junior-engineer level system definition and reproducible first-pass calculations.

## 2. Facility boundaries

- **Well:** an individual subsurface borehole and its wellhead/associated completion interface.
- **Well pad:** a surface location grouping several wellheads, local controls, utilities and electrical loads. SAWES assumes three wells per pad for the aggregate controls allowance.
- **Central utility/control building:** a hypothetical small gathering/control point supporting the three pads. It is not a process treatment plant.
- **Production facility / central processing facility:** a wider operating installation that may include gathering, separation, compression, treatment and export. Those process loads are excluded because no process design supports them.

The public Touat project description is used only to establish that real gas developments can include multiple producer wells, a treatment plant and gathering/export infrastructure. No Touat electrical configuration is inferred.

## 3. Operating cases

1. **Normal running case:** one unit of each duty/standby pair runs; maintenance socket loads apply explicit 0.30 demand factor; controls and continuously required shelter services are included.
2. **Motor-start case:** one 5.5 kW pad compressor or 15 kW central HVAC motor starts while remaining loads run. Screening compares 6× full-load current DOL and 3× controlled start at start PF 0.30. A 3× current-limited soft-start concept is carried provisionally; vendor torque, thermal and process review remain required.
3. **Outage case:** any single radial MV feeder or transformer fault removes its served area. No N-1 redundancy is claimed. Safety/control loads are provided with a provisional UPS input allowance, but autonomy and load list are not yet engineered.
4. **Fault case:** three-phase bolted fault screening at 6.6 kV and pad LV board; 6.6 kV earth-fault current is limited by the assumed neutral earthing resistor. Protection settings and selectivity are outside the current data basis.

## 4. Electrical architecture

Hypothetical upstream 30 kV source equivalent → one 250 kVA 30/6.6 kV transformer → 6.6 kV radial switchboard and four outgoing feeders → one 6.6/0.4 kV transformer at each pad and central building → 400/230 V LV boards → motors, utilities, lighting, controls and UPS input.

The 6.6 kV nominal distribution candidate is selected provisionally because it is an established industrial voltage class appropriate for several kilometre routes and materially reduces current compared with extending 400 V LV. The initial 5.5 kV concept is not retained as a nominal voltage: 5.5 kV appears in Article 50 of Executive Decree 21-261 as a regulatory service-voltage threshold for listed equipment, not as evidence that 5.5 kV is a preferred system voltage. Compare 6.6 kV against 11 kV using operator supply availability, equipment, cable and lifecycle data before a real project decision.

The 30 kV source is a study boundary, not an assertion of grid availability. Upstream line design, source protection and utility interconnection are excluded.

## 5. Design values

| Item | Preliminary value | Basis / status |
|---|---:|---|
| Frequency | 50 Hz | Assumed; confirm operator supply |
| Source equivalent | 30 kV, 250 MVA 3-phase fault level, X/R=10 | Hypothetical inputs, sensitivity required |
| Main transformer | 250 kVA, 30/6.6 kV Dyn11, uk=6%, P0=0.65 kW, Pk=3.25 kW | Assumed screening nameplate/loss data; 6.6 kV neutral grounded through an assumed 10 A NER; not vendor offer |
| MV distribution | 6.6 kV, radial | Provisional architecture |
| Pad transformers | 63 kVA each, 6.6/0.4 kV Dyn11, uk=4%, P0=0.18 kW, Pk=1.15 kW | Assumed screening data; grounded LV star neutral is a candidate TN-S source |
| Central transformer | 100 kVA, 6.6/0.4 kV Dyn11, uk=4%, P0=0.27 kW, Pk=1.75 kW | Assumed screening data; selected to give motor-start headroom |
| LV system | 400/230 V, 3-phase, 4-wire, 50 Hz | Phase balance not yet allocated; TN-S downstream is a candidate |
| LV voltage acceptance | Not established | 400 V is nominal reference only; no allowable deviation or operator band supplied; calculated deviation does not determine compliance |
| 6.6 kV neutral | NER limited to 10 A | Provisional; coordinate with cable screen, protection and transient/charging current |
| NER resistance | 381 Ω | Calculated as (6.6 kV/√3)/10 A; duty/voltage/thermal rating and protection coordination not selected |
| Outdoor Saharan electrical equipment design temperature | 55°C | Executive Decree 21-261 Article 53 for in-scope electrical equipment and cathodic-protection systems intended for Saharan climate |
| MV feeder route lengths | 0.15 km central; pads 0.8, 1.4, 2.0 km | Illustrative routing assumptions only |
| LV transformer-to-board length | 60 m central; 80 m per pad | Illustrative |
| MV cable | 3-core Cu XLPE 6/10(12) kV, 35 mm² screening candidate | Manufacturer catalogue provides a nominal ampacity and 1 s withstand; local installation corrections remain open |
| LV cable | Cu XLPE/PVC 0.6/1 kV, 4-core 50 mm² plus separate PE, screening candidate | Ampacity placeholder requires a specific product datasheet/installation calculation |

## 6. Load model

Load data are in `04_Engineering_Calculations/load_list.csv` and `05_Python/sawes/data.py`. Motor kW are shaft ratings; motor electrical input is computed as kW/efficiency. Other kW values are electrical inputs. Each duty/standby set includes both machines in connected load but only the duty unit in running demand. Running reactive power uses each item’s assumed power factor. The load model aggregates single-phase and three-phase LV loads as balanced three-phase equivalents; a real design needs phase-by-phase distribution and harmonic assessment.

Loads intentionally exclude ESPs, large artificial-lift motors, compressors, process separation/heating, a full firewater package, emergency generation, and long-term camp facilities. These are not defensibly sized without process and operating data.

## 7. Regulatory and standards basis

The official JORADP text for Executive Decree 21-261 (Journal officiel No. 49, 22 June 2021) is relevant because Article 1 concerns electrical equipment integrated into hydrocarbon-sector installations. Article 50 lists electrical equipment/components/accessories with service voltage >=5,500 V, neutral earthing resistance, gas-insulated substations, renewable generation equipment and cathodic-protection equipment. Article 53 gives 55°C for electrical equipment and cathodic-protection systems for Saharan climate. Articles 54 and 55 call for short-circuit and hazardous-area considerations. Exact dossier, approval, product scope and current amendment applicability require project-specific regulatory review; this portfolio is not a regulatory submission.

Candidate standards (catalogue scope verified, detailed clauses not available locally): IEC 61936-1:2021 for >1 kV AC installations; IEC 60364 series for LV installations and protection; IEC 60909-0:2016 for short-circuit methods; IEC 60076 series for transformers; IEC 60502-2:2014 + AMD1:2024 for MV cable products; IEC 60287-1-1:2023 for cable current rating/loss method; IEC 62271-200:2021 + AMD1:2024 for MV metal-enclosed switchgear; IEC 60079-10-1:2020 for hazardous-area classification; IEC 60364-5-54:2011 + AMD1:2021 for LV earthing/protective conductors; IEC 60255-1:2022 for protection equipment common requirements. Standards lifecycle, Algerian adoption, contract hierarchy and detailed requirements need confirmation before real design.

## 8. Information needed to advance beyond screening

Site coordinates and design meteorology; utility voltage/fault level/X/R and grounding; process equipment and operating modes; route survey; soil temperature, thermal resistivity and electrical resistivity; manufacturer transformer and cable datasheets; cable grouping/duct/trench detail; hazardous-area classification dossier; fault-clearing times and relay/device curves; protection and earthing philosophy; operator standards; equipment location/ventilation; motor starting curves; harmonic data; UPS loads/autonomy; availability targets and maintenance concept.

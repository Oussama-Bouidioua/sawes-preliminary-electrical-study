# SAWES | Sahara Remote Wellsite Electrical Supply

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](calculations/)

**A hypothetical preliminary electrical engineering portfolio study** for a remote wellsite cluster in the Algerian Sahara. The public package brings together a reproducible Python model, a calculation workbook, a technical report and a reviewed single-line drawing.

> **Study status:** preliminary and hypothetical. SAWES is not an operating facility or an actual operator project. It is not a regulatory submission, procurement basis or construction design.

## At a glance

- 30 kV source equivalent feeding a 6.6 kV radial network and 400/230 V local systems.
- Three pad transformers rated 63 kVA each and one central transformer rated 100 kVA.
- Modeled running demand: 144.31 kW, 65.64 kvar and 158.54 kVA at 0.910 power factor.
- Calculated LV bus voltages: 378.19–379.10 V, or 5.22–5.45% below nominal 400 V. No project voltage acceptance band was supplied, so compliance is not determined.
- Estimated three-phase fault screens: 0.359 kA at the 6.6 kV bus and 1.374–1.917 kA at LV boards.

All values follow declared assumptions; they are not confirmed site data.

## System concept

```mermaid
flowchart LR
    S[30 kV source equivalent] --> T[250 kVA<br/>30/6.6 kV transformer]
    T --> B[6.6 kV radial bus]
    B --> P1[Pad 01<br/>63 kVA]
    B --> P2[Pad 02<br/>63 kVA]
    B --> P3[Pad 03<br/>63 kVA]
    B --> C[Central building<br/>100 kVA]
    P1 --> L1[400/230 V loads]
    P2 --> L2[400/230 V loads]
    P3 --> L3[400/230 V loads]
    C --> LC[400/230 V loads]
```

## Explore the deliverables

- [Preliminary electrical report (PDF)](reports/SAWES_Preliminary_Electrical_Study.pdf) | [Editable DOCX](reports/SAWES_Preliminary_Electrical_Study.docx) | [Markdown](reports/SAWES_Preliminary_Electrical_Study.md)
- [Calculation workbook](calculations/SAWES_Electrical_Study.xlsx)
- [Accepted Rev 0.2 single-line drawing (A2 PDF)](drawings/SAWES_SLD_R0_2_A2.pdf) | [DXF source](drawings/SAWES_SLD_R0_2.dxf)
- [Design basis](design-basis/SAWES_Design_Basis.md)
- [Equipment and cable schedule](equipment/Equipment_and_Cable_Schedule.md)
- [Calculation register](project-management/CALCULATION_REGISTER.md) | [Assumptions register](project-management/ASSUMPTIONS_REGISTER.md)
- [Final review and limitations](qa/FINAL_REVIEW.md)

## Reproduce the Python checks

Use Python 3.12 or later. In PowerShell, from the repository root:

```powershell
python -m pip install -r calculations/requirements.txt
python -m unittest discover -s calculations/tests -v
```

The model and its boundaries are documented in the [technical report](reports/SAWES_Preliminary_Electrical_Study.md) and [calculation register](project-management/CALCULATION_REGISTER.md). The workbook and drawing are included as review deliverables.

## Important engineering limits

- The 108.19 A LV cable value is a preliminary temperature-corrected screen at assumed 55°C soil, not a full IEC 60287 ampacity calculation or final cable rating.
- Utility source limits, actual cable routes and soil, manufacturer guarantees, protection curves, motor data, earthing measurements and operator criteria are not available.
- No relay settings, protection selectivity, hazardous-area classification, touch/step safety or voltage compliance conclusion is claimed.

See the report and final review for the full limitations and required real-project verification.

## License and privacy

Original SAWES-authored material in this package is provided under the [MIT License](LICENSE). Third-party standards and manufacturer information remain subject to their owners’ terms. Private Arabic learning materials and personal files are excluded from this public repository.

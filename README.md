# SAWES — Sahara Remote Wellsite Electrical Supply

SAWES is a hypothetical, independent preliminary electrical engineering portfolio study for a small remote wellsite cluster in the Algerian Sahara. It illustrates how a 30 kV source equivalent could supply a 6.6 kV radial distribution network and local 400/230 V systems for three well pads and a small central utility/control building.

**Status:** preliminary educational study. SAWES is not a Sonatrach project, an operating installation, a regulatory submission, or an approved construction design.

## Current screening results

- Running demand: 144.3 kW, 65.6 kvar, 158.5 kVA at 0.91 PF.
- Provisional main transformer loading: 63.4% from nominal load S, 67.0% from solved current.
- Provisional 63 kVA pad transformer loading: 56.9% each; the 100 kVA central transformer carries about 51.0%.
- Iterative balanced constant-PQ 400 V board voltages: 378.19–379.10 V (−5.22% to −5.45% from nominal). No project voltage acceptance band was supplied; compliance is not determined.
- Three-phase fault screens: about 0.359 kA at the 6.6 kV bus and 1.373–1.917 kA across LV boards.
- A 3× FLA controlled-start concept reduces the modeled central HVAC motor start loading to 81.9% of its 100 kVA transformer; vendor data are still required.

These are calculations from declared hypothetical assumptions. The source strength, process loads, route lengths, transformer losses/impedances, cable installation and hazardous-area data are not site/vendor confirmed. The 108.19 A LV cable value is a preliminary temperature-corrected screen, not an IEC 60287 rating. Read the design basis and limitations before using a result.

## Project structure

- `01_Project_Management/` persistent state and decision/assumption/source registers
- `02_Research_and_References/` research notes
- `03_Design_Basis/` scenario and design basis
- `04_Engineering_Calculations/` load list and generated results
- `05_Python/` reproducible calculation code and tests
- `06_Excel/` calculation workbook
- `07_Equipment_and_Datasheets/` equipment basis and candidate data
- `08_Engineering_Drawings/` DXF and AutoCAD automation sources
- `09_Engineering_Reports/` public technical report
- `10_QA_QC/` environment audit and review evidence
- `11_GitHub_Delivery/repository/` public-only package under preparation
- `12_Private_Learning_Report/` private Arabic interview learning material; never publish this folder

## Reproduce calculations

Requires Python 3.12+ and the pinned packages in `05_Python/requirements.txt`.

```powershell
cd .\05_Python
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python build_deliverables.py
```

The script writes the load schedule and JSON results to `04_Engineering_Calculations/` and creates the editable workbook in `06_Excel/`. LibreOffice was used to recalculate the workbook formulas in the recorded QA check. CAD Rev 0.1 failed readability review; Rev 0.2 was converted by the user in AutoCAD 2023. A one-page A2 landscape vector PDF was generated directly from the unchanged R0.2 DXF and visually checked. See `08_Engineering_Drawings/README_AUTOCAD_CHECKPOINT.md`.

## Method and references

The package computes load P/Q/S, manufacturer-data-informed cable screens, first-order voltage regulation, a balanced iterative constant-PQ radial load flow, estimated losses, motor-start voltage sensitivity, NER/cable charging, and three-phase fault screening. Independent checks and limits are recorded in the engineering report and registers. The calculation details and source limitations are documented in the technical report and registers.

Official source: [Algerian Executive Decree 21-261, Journal officiel No. 49](https://joradp.dz/FTP/jo-francais/2021/F2021049.pdf). Article 50’s 5.5 kV criterion is a scope threshold for named electrical-equipment categories; it is not a nominal-voltage recommendation. Article 53 sets 55°C design temperature for relevant Saharan electrical equipment and cathodic-protection systems.

Other candidate IEC sources include [IEC 61936-1](https://webstore.iec.ch/en/publication/69750), [IEC 60909-0](https://webstore.iec.ch/en/publication/24100), [IEC 60287-1-1](https://webstore.iec.ch/en/publication/68118), [IEC 60502-2 consolidated publication](https://webstore.iec.ch/en/publication/95394), and [IEC 60079-10-1](https://webstore.iec.ch/en/publication/63327). The catalogue scope pages are public; detailed standards text was not available locally, so no clause-by-clause compliance claim is made.

## Limitations

No actual source/utility, coordinates, process design, well completion data, cable route survey, geotechnical data, manufacturer guarantees, hazardous-area classification or operator standards are available. As a result, cable ampacity correction, earthing/touch-step safety, fault selectivity, relay settings, equipment certification, motor starting acceptance and availability are not fully verified. The study must not be used for procurement, construction or operation.

## License and public packaging

The curated public package in `11_GitHub_Delivery/repository/` includes an MIT license for original SAWES-authored material. Third-party standards and manufacturer information remain subject to their owners’ terms. The package was prepared and scanned locally; it has not been published or pushed to GitHub.


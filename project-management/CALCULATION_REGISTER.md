# Calculation Register

| ID | Calculation | Inputs / method | Output / independent evidence | Status and limits |
|---|---|---|---|---|
| C-001 | Load aggregation P/Q/S | Load schedule; motor shaft-to-input, PF and explicit diversity | JSON, workbook Load List/Summary; independent verification recomputes P/Q/S | Verified for declared hypothetical load register |
| C-002 | Transformer loading and losses | Candidate ratings, assumed uk/P0/Pk; nominal and solved-current results | Workbook Transformer Sizing; JSON | Screening only; no supplier guarantees, thermal or growth certification |
| C-003 | MV/LV cables | Manufacturer R/X and reference ampacity; route lengths; LV R20 temperature-corrected | workbook Cable Checks and Ampacity Sensitivity; JSON | Reference screens only; site correction and exact install open |
| C-004 | Radial load flow | Balanced positive sequence, constant P/Q, source + series transformer/cable impedances | JSON `iterative_load_flow`, workbook Iterative Load Flow | Converged 9 iterations; independent fixed-point cross-check <0.005 V per LV bus; no dynamic/imbalance model |
| C-005 | Three-phase fault screen | 250 MVA/XR10 hypothetical source; assumed transformer/cable impedances | JSON and workbook Short Circuit | Preliminary equivalent network; utility max/min and IEC 60909 detail open |
| C-006 | First-order regulation cross-check | ΔV≈√3IL(Rcosφ+Xsinφ), transformer R/X | workbook Voltage Profile and JSON | Transparent approximate cross-check; superseded for normal LV profile by C-004 |
| C-007 | Losses | 3I²RL and transformer P0+Pk loading² | JSON and workbook | LV R updated to 0.4935 Ω/km screening R90; no reactive loss or voltage-dependent loads |
| C-008 | Motor start | Assumed 6×/3× FLA, start PF .30; constant-PQ load-flow surrogate | JSON and workbook Motor Starting, with local/minimum LV V | Screening only; requires motor data and dynamic start study |
| C-009 | NER/cable charging | Vph/10 A; Prysmian cable charging scaled for 6.6 kV and 4.35 km | JSON, Earthing Screen, manual independent checks | Other network capacitance and actual NER duty unknown |
| C-010 | LV cable ampacity sensitivity | Nexans 153 A reference at ground 20°C; sqrt thermal-difference screen | JSON and workbook Ampacity Sensitivity; 108.19 A at assumed 55°C soil | Preliminary temperature-corrected screen only; not IEC 60287 or final rating; installation and soil parameters unknown |
| C-011 | PE adiabatic withstand | I=kS/√t, k=143 conditional | JSON, report and earthing note | Requires protective clearing curve and exact materials/temperature limits |
| C-012 | Reliability/FMEA | Qualitative component consequence and maintenance review | `07_Equipment_and_Datasheets/Protection_Earthing_Reliability_Study.md` | No numerical availability or RPN without failure/repair/process datasets |
| C-013 | LV nominal-voltage deviation | Iterative balanced constant-PQ load flow; deviation=(V−400 V)/400 V | JSON `iterative_load_flow`; workbook Iterative Load Flow; English report table | Calculated deviations only; no project acceptance criterion, so compliance is not determined |

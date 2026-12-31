# SAWES Final Portfolio QA Review

**Review revision:** 0.6 | **Date:** 30 December 2026 | **Result:** Pass for the stated hypothetical preliminary portfolio scope; actual-site engineering remains input-gated.

## Scope and acceptance statement

The work products, code, reports, source records, calculations, workbook and accepted Rev 0.2 CAD/PDF were reconciled. No GUI automation was used. The user accepted the R0.2 CAD/PDF checkpoint. The overall engineering portfolio is presented as a complete hypothetical preliminary study with explicit unresolved real-project inputs; it is not an approved construction package.

## Verification evidence

- **Load model:** Python totals 144.3138 kW, 65.6424 kvar and 158.5415 kVA, PF 0.91026. An independent implementation recomputed P/Q/S from the load register and matched within 1e-9.
- **Cable update:** MV uses manufacturer R90 AC 0.668 Ω/km and X 0.125 Ω/km. LV starts from Nexans DC R20 0.387 Ω/km, then uses 0.4935 Ω/km as a temperature-corrected DC screening value at 90°C. The 153 A Nexans buried rating is a reference point only. The 108.19 A result at assumed 55°C soil is a preliminary temperature-corrected screen, not a full IEC 60287 calculation or final cable rating. Actual soil temperature/resistivity, burial and duct/trench geometry, thermal backfill, spacing/grouping, loaded conductors and exact cable construction are open.
- **Transformer loading:** nominal demand ratios are 63.4% main, 56.9% pads, 51.0% central; solved-current ratios are 67.0%, 60.2% and 53.8%.
- **Solved transformer loading:** 67.0% main, 60.2% per pad and 53.8% central, compared with nominal-voltage load ratios of 63.4%, 56.9% and 51.0%.
- **Load flow:** constant-PQ balanced backward/forward sweep converged in nine iterations. Solved LV buses are approximately 378.19–379.10 V, deviations of −5.22% to −5.45% from nominal 400 V. No project-specific acceptance band was supplied or adopted, so compliance is not determined. A separately coded fixed-point check reproduced each bus within 0.005 V.
- **Losses:** solved-current LV cable loss 1.5998 kW; MV 0.0993 kW; local transformer 2.5660 kW; main transformer 2.1092 kW; total 6.3743 kW. An independent converged-current loss ledger matches every category within 1e-5 kW.
- **Fault and NER:** 30 kV source equivalent 4.811 kA; 6.6 kV bus three-phase screen 0.3586 kA; LV bus screens 1.3736–1.9170 kA. The 10 A NER is resistive only; cable charging adds estimated 3.610 A, for 10.632 A vector magnitude before other system capacitance. NER resistance/power/10 s energy are 381.05 Ω, 38.105 kW and 381.05 kJ.
- **Motor start:** four one-at-a-time cases at 6× FLA and 3× FLA, PF 0.30. The voltage output is explicitly a constant-PQ sensitivity surrogate, not dynamic motor simulation.
- **Software tests:** 10 `unittest` cases pass, including load aggregation, current/drop, transformer, short-circuit, cable ampacity sensitivity and iterative load-flow convergence.
- **Workbook:** 12 sheets, recalculated by LibreOffice. Formula scan found zero spreadsheet error cells. Cached Load Summary values and iterative LV voltages reconcile exactly with the JSON to numeric precision. Workbook exported to a 12-page PDF for print-layout review.
- **Reports:** English report rendered to a 6-page PDF; private Arabic learning report rendered to an 8-page PDF. Full-page contact sheets were visually inspected. Text is present on every page; English references have a dedicated final page. Arabic guide remains outside public package.
- **Drawing:** user's Rev 0.2 CAD/PDF acceptance stands. The PDF is one complete A2 landscape vector page generated from the unchanged R0.2 DXF; the supplied AutoCAD screenshot is consistent. CAD review record Q-014 has page dimensions and clipping evidence.
- **Public package:** an explicit file allowlist is used. No private Arabic report, attachments, backups, DWG lock/backup artifacts, absolute SCR path or environment files are included. A 29-file allowlisted package passed the programmatic path/credential/privacy/artifact scan. The script dry-run and `-WhatIf` path both passed; no commit or remote was configured.

## Material limitations / real-site closeout gates

The following cannot be closed from available hypothetical inputs: utility maximum/minimum fault and voltage envelope; operator standard and regulatory approval route; actual load/process and motor sheets; transformer and switchgear guaranteed data; actual cable trench/duct/grouping/soil conditions; conductor and protection time-current curves; neutral and cable screen grounding; soil resistivity, grid geometry and touch/step assessment; hazardous-area release classification; UPS autonomy/safe state; harmonic and lightning risk inputs; and availability/repair datasets. No numeric protection settings, Ex zone, procurement rating, touch/step result or numerical availability is asserted.

## Retained backup

A SHA-256-listed technical-review checkpoint is stored under `10_QA_QC/backups/technical_review_2026-12-30/`. Earlier Rev 0.2 CAD source backups remain in `08_Engineering_Drawings/backup/before_R0_2_review/`.


## Focused final correction pass

The English report now renders the motor efficiency and reactive power equations with defined symbols and units. Its transformer schedule wording is explicit: three 63 kVA pad transformers and one 100 kVA central transformer. The stale 4.34 kW transformer-loss statement was corrected to 4.675 kW at converged solved currents (2.566 kW local plus 2.109 kW main), with no design input changed. The workbook now reports LV deviations from 400 V and matches the JSON. The approved Rev 0.2 drawing is unchanged.

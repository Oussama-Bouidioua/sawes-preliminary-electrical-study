"""Build SAWES workbook and machine-readable calculation summary."""
from __future__ import annotations
import csv, json, math
from pathlib import Path
from sawes.data import LOADS, SYSTEM
from sawes.calculations import aggregate_loads, line_current_a, cable_drop_v, transformer_impedance_ohm, transformer_r_x_ohm, transformer_drop_pct, short_circuit_3ph_ka, transformer_loading_pct, cable_adiabatic_withstand_ka, motor_start_case, screened_buried_ampacity_a, radial_load_flow_pu

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "06_Excel"
CALC = ROOT / "04_Engineering_Calculations"
OUT.mkdir(exist_ok=True)
CALC.mkdir(exist_ok=True)

def run() -> dict:
    areas = aggregate_loads(LOADS)
    p_total = sum(x["running_kw"] for x in areas.values())
    q_total = sum(x["running_kvar"] for x in areas.values())
    s_total = math.hypot(p_total, q_total)
    mv_results = {}
    total_mv_loss_kw = 0.0
    for area, row in areas.items():
        v = SYSTEM["mv_voltage_kv"] * 1000
        current = line_current_a(row["running_kw"], row["running_kvar"], v)
        length = SYSTEM["routes_km"][area]
        drop = cable_drop_v(current, length, SYSTEM["mv_cable_r_ohm_km_90c"], SYSTEM["mv_cable_x_ohm_km"], row["running_pf"])
        r = SYSTEM["mv_cable_r_ohm_km_90c"] * length
        loss = 3 * current**2 * r / 1000
        total_mv_loss_kw += loss
        mv_results[area] = {"current_a": current, "route_km": length, "drop_v": drop, "drop_pct": 100*drop/v, "loss_kw": loss}

    lv_results = {}
    transformer_loss_kw = 0.0
    total_lv_loss_kw = 0.0
    for area, row in areas.items():
        kva = row["running_kva"]
        is_central = area == "CENTRAL"
        rating = SYSTEM["central_transformer_kva"] if is_central else SYSTEM["pad_transformer_kva"]
        uk = SYSTEM["central_transformer_uk_pct"] if is_central else SYSTEM["pad_transformer_uk_pct"]
        p0 = SYSTEM["central_transformer_p0_kw"] if is_central else SYSTEM["pad_transformer_p0_kw"]
        pk = SYSTEM["central_transformer_pk_kw"] if is_central else SYSTEM["pad_transformer_pk_kw"]
        current = line_current_a(row["running_kw"], row["running_kvar"], SYSTEM["lv_voltage_v"])
        length = SYSTEM["lv_route_m"][area] / 1000
        drop = cable_drop_v(current, length, SYSTEM["lv_cable_r_ohm_km_90c"], SYSTEM["lv_cable_x_ohm_km"], row["running_pf"])
        ampacity = screened_buried_ampacity_a(SYSTEM["lv_cable_base_ampacity_a_ground20c"], SYSTEM["design_ambient_c"], reference_soil_c=SYSTEM["lv_soil_reference_c"])
        loss = 3 * current**2 * SYSTEM["lv_cable_r_ohm_km_90c"] * length / 1000
        total_lv_loss_kw += loss
        trans_loss = p0 + pk * (kva / rating)**2
        transformer_loss_kw += trans_loss
        tr_drop = transformer_drop_pct(kva, rating, uk, pk, row["running_pf"])
        lv_results[area] = {"current_a": current, "route_km": length, "drop_v": drop, "drop_pct": 100*drop/SYSTEM["lv_voltage_v"], "loss_kw": loss, "ampacity_screen_a": ampacity, "ampacity_margin_a": ampacity-current, "transformer_kva": rating, "transformer_loading_pct": transformer_loading_pct(kva, rating), "transformer_drop_pct": tr_drop, "transformer_loss_kw": trans_loss}

    main_z = transformer_impedance_ohm(SYSTEM["mv_voltage_kv"]*1000, SYSTEM["main_transformer_kva"], SYSTEM["main_transformer_uk_pct"])
    main_tr_drop = transformer_drop_pct(s_total, SYSTEM["main_transformer_kva"], SYSTEM["main_transformer_uk_pct"], SYSTEM["main_transformer_pk_kw"], p_total/s_total)
    main_loss_kw = SYSTEM["main_transformer_p0_kw"] + SYSTEM["main_transformer_pk_kw"]*(s_total/SYSTEM["main_transformer_kva"])**2
    # Complex series impedances are added per phase, with transformer resistive
    # part estimated from assumed rated copper loss and X/R from uk.
    source_z_30 = (SYSTEM["source_voltage_kv"]**2) / SYSTEM["source_fault_mva_3ph"]
    source_abs_mv = source_z_30 * (SYSTEM["mv_voltage_kv"] / SYSTEM["source_voltage_kv"])**2
    source_xr = SYSTEM["source_xr"]
    source_z_mv_complex = complex(source_abs_mv/math.sqrt(1+source_xr**2), source_abs_mv*source_xr/math.sqrt(1+source_xr**2))
    main_z_complex = transformer_r_x_ohm(SYSTEM["mv_voltage_kv"]*1000, SYSTEM["main_transformer_kva"], SYSTEM["main_transformer_uk_pct"], SYSTEM["main_transformer_pk_kw"])
    z_mv = abs(main_z_complex + source_z_mv_complex)
    i_mv = short_circuit_3ph_ka(SYSTEM["mv_voltage_kv"]*1000, z_mv)
    main_z_lv_complex = main_z_complex * (400/6600)**2
    source_z_lv_complex = source_z_mv_complex * (400/6600)**2
    i_lv_by_area = {}
    for area in areas:
        central = area == "CENTRAL"
        local_rating = SYSTEM["central_transformer_kva"] if central else SYSTEM["pad_transformer_kva"]
        local_uk = SYSTEM["central_transformer_uk_pct"] if central else SYSTEM["pad_transformer_uk_pct"]
        local_pk = SYSTEM["central_transformer_pk_kw"] if central else SYSTEM["pad_transformer_pk_kw"]
        local_z = transformer_r_x_ohm(400, local_rating, local_uk, local_pk)
        mv_z = complex(SYSTEM["mv_cable_r_ohm_km_90c"], SYSTEM["mv_cable_x_ohm_km"]) * SYSTEM["routes_km"][area] * (400/6600)**2
        lv_z = complex(SYSTEM["lv_cable_r_ohm_km_90c"], SYSTEM["lv_cable_x_ohm_km"]) * (SYSTEM["lv_route_m"][area]/1000)
        i_lv_by_area[area] = short_circuit_3ph_ka(400, abs(source_z_lv_complex + main_z_lv_complex + mv_z + local_z + lv_z))
    end_voltage = {}
    for area, row in areas.items():
        loss_pct = main_tr_drop + mv_results[area]["drop_pct"] + lv_results[area]["transformer_drop_pct"] + lv_results[area]["drop_pct"]
        end_voltage[area] = {"estimated_drop_pct": loss_pct, "estimated_lv_v": SYSTEM["lv_voltage_v"]*(1-loss_pct/100)}

    start_results = {}
    motor_specs = {"CENTRAL": (15.0,.88,.90), "PAD-01": (5.5,.84,.88), "PAD-02": (5.5,.84,.88), "PAD-03": (5.5,.84,.88)}
    for area,(shaft_kw,pf,eta) in motor_specs.items():
        rating = SYSTEM["central_transformer_kva"] if area == "CENTRAL" else SYSTEM["pad_transformer_kva"]
        cases = {}
        for label,multiple in (("DOL_screen_6x",6.0),("soft_start_screen_3x",3.0)):
            case = motor_start_case(areas[area]["running_kw"],areas[area]["running_kvar"],shaft_kw,pf,eta,multiple,.30,rating)
            system_p = p_total-areas[area]["running_kw"]+case["area_start_kw"]
            system_q = q_total-areas[area]["running_kvar"]+case["area_start_kvar"]
            case["main_transformer_loading_pct"] = transformer_loading_pct(math.hypot(system_p,system_q),SYSTEM["main_transformer_kva"])
            start_loads={a:(r["running_kw"],r["running_kvar"]) for a,r in areas.items()}
            start_loads[area]=(case["area_start_kw"],case["area_start_kvar"])
            case["load_flow_voltage_by_area_v"] = radial_load_flow_pu(start_loads,SYSTEM["routes_km"],SYSTEM["lv_route_m"],SYSTEM)["areas"]
            cases[label] = case
        start_results[area] = cases

    soil_ampacity = {str(int(t)): screened_buried_ampacity_a(SYSTEM["lv_cable_base_ampacity_a_ground20c"], t, reference_soil_c=SYSTEM["lv_soil_reference_c"]) for t in SYSTEM["lv_soil_screen_c"]}
    load_flow = radial_load_flow_pu({a:(r["running_kw"],r["running_kvar"]) for a,r in areas.items()}, SYSTEM["routes_km"], SYSTEM["lv_route_m"], SYSTEM)
    # Recalculate operating losses from converged constant-PQ branch currents.
    total_mv_loss_kw = 0.0
    total_lv_loss_kw = 0.0
    transformer_loss_kw = 0.0
    sbase_kva = SYSTEM["main_transformer_kva"]
    ibase_mv = sbase_kva*1000/(math.sqrt(3)*SYSTEM["mv_voltage_kv"]*1000)
    for area, row in lv_results.items():
        ipu=load_flow["branch_current_pu"][area]
        imv=ipu*ibase_mv
        ilv=load_flow["areas"][area]["current_a"]
        mv_loss=3*imv*imv*SYSTEM["mv_cable_r_ohm_km_90c"]*SYSTEM["routes_km"][area]/1000
        lv_loss=3*ilv*ilv*SYSTEM["lv_cable_r_ohm_km_90c"]*SYSTEM["lv_route_m"][area]/1000/1000
        central=area=="CENTRAL"
        rating=SYSTEM["central_transformer_kva"] if central else SYSTEM["pad_transformer_kva"]
        p0=SYSTEM["central_transformer_p0_kw"] if central else SYSTEM["pad_transformer_p0_kw"]
        pk=SYSTEM["central_transformer_pk_kw"] if central else SYSTEM["pad_transformer_pk_kw"]
        tr_loss=p0+pk*(ipu/(rating/sbase_kva))**2
        mv_results[area]["load_flow_current_a"]=imv
        mv_results[area]["load_flow_loss_kw"]=mv_loss
        row["load_flow_current_a"]=ilv
        row["loss_kw"]=lv_loss
        row["transformer_loss_kw"]=tr_loss
        row["load_flow_transformer_loading_pct"]=100*ipu/(rating/sbase_kva)
        total_mv_loss_kw+=mv_loss; total_lv_loss_kw+=lv_loss; transformer_loss_kw+=tr_loss
    main_loss_kw=SYSTEM["main_transformer_p0_kw"]+SYSTEM["main_transformer_pk_kw"]*load_flow["common_current_pu"]**2
    phase_v = SYSTEM["mv_voltage_kv"]*1000/math.sqrt(3)
    ic_phase_total = SYSTEM["mv_cable_charging_current_a_phase_km_at_6_35kv"]*(SYSTEM["mv_voltage_kv"]/math.sqrt(3)/6.35)*sum(SYSTEM["routes_km"].values())
    ic_earth = 3*ic_phase_total
    ner_r = phase_v/SYSTEM["ner_fault_a"]
    result = {
        "status": "hypothetical preliminary study; not for construction",
        "areas": areas,
        "totals": {"connected_kw": sum(x["connected_kw"] for x in areas.values()), "running_kw": p_total, "running_kvar": q_total, "running_kva": s_total, "running_pf": p_total/s_total, "main_transformer_loading_pct": transformer_loading_pct(s_total, SYSTEM["main_transformer_kva"]), "iterative_main_transformer_loading_pct":100*load_flow["common_current_pu"], "mv_cable_loss_kw": total_mv_loss_kw, "lv_cable_loss_kw": total_lv_loss_kw, "distribution_transformer_loss_kw": transformer_loss_kw, "main_transformer_loss_kw": main_loss_kw, "all_estimated_losses_kw": total_mv_loss_kw+total_lv_loss_kw+transformer_loss_kw+main_loss_kw},
        "mv_feeders": mv_results,
        "lv_feeders": lv_results,
        "voltage_profile": end_voltage,
        "iterative_load_flow": load_flow,
        "ampacity_sensitivity": {"method":"screen only: Iref*sqrt((90-Tsoil)/(90-20)); assumes reference burial geometry, soil resistivity and no grouping; not IEC 60287", "soil_c_to_ampacity_a":soil_ampacity},
        "fault_screening": {"source_30kv_3ph_ka":SYSTEM["source_fault_mva_3ph"]/(math.sqrt(3)*SYSTEM["source_voltage_kv"]), "main_transformer_z_ohm_6k6": main_z, "source_z_ohm_6k6_magnitude": source_abs_mv, "mv_3ph_ka_at_6k6_bus": i_mv, "lv_3ph_ka_by_area": i_lv_by_area, "mv_earth_fault_resistive_a": SYSTEM["ner_fault_a"], "mv_cable_capacitive_earth_fault_a_est":ic_earth, "mv_earth_fault_total_a_est":math.hypot(SYSTEM["ner_fault_a"],ic_earth), "ner_resistance_ohm":ner_r, "ner_resistive_duty_kw":SYSTEM["ner_fault_a"]**2*ner_r/1000, "ner_energy_kj_at_assumed_duration":SYSTEM["ner_fault_a"]**2*ner_r*SYSTEM["ner_duration_s_assumed_for_energy_screen"]/1000},
        "cable_short_circuit_screening": {"mv_35mm2_conductor_ka_1s_catalogue": SYSTEM["mv_cable_short_circuit_ka_1s"], "lv_50mm2_conductor_ka_1s_adiabatic_k143": cable_adiabatic_withstand_ka(SYSTEM["lv_cable_adiabatic_k_a_sqrt_s_per_mm2"], SYSTEM["lv_cable_size_mm2"], 1.0)},
        "motor_starting": start_results,
        "system": SYSTEM,
    }
    (CALC / "calculation_summary.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    write_workbook(areas, mv_results, lv_results, result)
    write_load_csv()
    return result

def write_load_csv() -> None:
    with (ROOT / "04_Engineering_Calculations" / "load_list.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Tag","Area","Description","Installed qty","Running qty","Rated kW (motor shaft; other electrical input)","Voltage V","PF","Efficiency","Demand factor","Motor","Essential","Note"])
        for l in LOADS:
            w.writerow([l.tag,l.area,l.description,l.quantity_installed,l.quantity_running,l.rated_kw,l.voltage_v,l.power_factor,l.efficiency,l.demand_factor,l.motor,l.essential,l.note])

def write_workbook(areas, mv, lv, result) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.table import Table, TableStyleInfo
    wb = Workbook()
    basis = wb.active; basis.title = "Design Basis"
    basis.append(["SAWES | Design Basis and Assumptions"])
    basis.append(["Hypothetical preliminary portfolio study; not a construction design"])
    basis.append(["Parameter","Value","Unit","Basis / limitation"])
    rows = [
        ("Frequency",SYSTEM["frequency_hz"],"Hz","Provisional design basis"),
        ("Upstream equivalent voltage",SYSTEM["source_voltage_kv"],"kV","Hypothetical source boundary"),
        ("Distribution voltage",SYSTEM["mv_voltage_kv"],"kV","Candidate industrial system; compare alternatives"),
        ("LV voltage",SYSTEM["lv_voltage_v"],"V","400/230 V basis"),
        ("Saharan design temperature",SYSTEM["design_ambient_c"],"°C","Executive Decree 21-261 Art. 53 for in-scope equipment"),
        ("Source 3-phase fault level",SYSTEM["source_fault_mva_3ph"],"MVA","Hypothetical; utility value needed for real design"),
        ("Main transformer",SYSTEM["main_transformer_kva"],"kVA","30/6.6 kV, uk assumed 6%"),
        ("Pad transformers",SYSTEM["pad_transformer_kva"],"kVA each","6.6/0.4 kV, uk assumed 4%"),
        ("Central transformer",SYSTEM["central_transformer_kva"],"kVA","6.6/0.4 kV; larger rating selected for motor-start margin"),
        ("NER resistive component",SYSTEM["ner_fault_a"],"A","Provisional resistive component; cable charging adds capacitive component"),
        ("Neutral earthing resistor resistance",(SYSTEM["mv_voltage_kv"]*1000/math.sqrt(3))/SYSTEM["ner_fault_a"],"ohm","R = phase-neutral voltage / assumed 10 A; energy/time rating not selected"),
        ("Main transformer vector group",SYSTEM["main_transformer_vector_group"],"-","Assumed delta 30 kV / grounded-wye 6.6 kV neutral through NER"),
        ("Local transformer vector group",SYSTEM["local_transformer_vector_group"],"-","Assumed delta MV / grounded-wye LV; verify phase displacement and operator practice"),
    ]
    for row in rows: basis.append(row)
    loads = wb.create_sheet("Load List")
    loads.append(["Tag","Area","Description","Installed qty","Running qty","Rated kW","Voltage V","PF","Efficiency","Demand factor","Motor","Essential","Note","Connected kW","Running kW","Running kvar","Running kVA"])
    for i,l in enumerate(LOADS, start=2):
        loads.append([l.tag,l.area,l.description,l.quantity_installed,l.quantity_running,l.rated_kw,l.voltage_v,l.power_factor,l.efficiency,l.demand_factor,l.motor,l.essential,l.note,
          f'=D{i}*F{i}*IF(K{i},1/I{i},1)',f'=E{i}*F{i}*IF(K{i},1/I{i},1)*J{i}',f'=O{i}*TAN(ACOS(H{i}))',f'=SQRT(O{i}^2+P{i}^2)'])
    summary = wb.create_sheet("Load Summary")
    summary.append(["SAWES | Load Summary"]); summary.append(["Area","Connected kW","Running kW","Running kvar","Running kVA","PF"])
    for row,area in enumerate(sorted(areas),start=3):
        summary.append([area,f'=SUMIF(\'Load List\'!B:B,A{row},\'Load List\'!N:N)',f'=SUMIF(\'Load List\'!B:B,A{row},\'Load List\'!O:O)',f'=SUMIF(\'Load List\'!B:B,A{row},\'Load List\'!P:P)',f'=SQRT(C{row}^2+D{row}^2)',f'=IFERROR(C{row}/E{row},1)'])
    summary.append(["TOTAL","=SUM(B3:B6)","=SUM(C3:C6)","=SUM(D3:D6)","=SQRT(C7^2+D7^2)","=IFERROR(C7/E7,1)"])
    tr = wb.create_sheet("Transformer Sizing")
    tr.append(["Area","Demand kVA","Transformer kVA","Loading at nominal V %","P0 kW assumed","Pk kW assumed","Loss at nominal voltage kW","uk %","Loss at solved voltage kW","Loading at solved V %"])
    for row,area in enumerate(sorted(areas),start=2):
        central = area == "CENTRAL"
        rating = SYSTEM["central_transformer_kva"] if central else SYSTEM["pad_transformer_kva"]
        p0 = SYSTEM["central_transformer_p0_kw"] if central else SYSTEM["pad_transformer_p0_kw"]
        pk = SYSTEM["central_transformer_pk_kw"] if central else SYSTEM["pad_transformer_pk_kw"]
        uk = SYSTEM["central_transformer_uk_pct"] if central else SYSTEM["pad_transformer_uk_pct"]
        tr.append([area,f"='Load Summary'!E{row+1}",rating,f'=B{row}/C{row}*100',p0,pk,f'=E{row}+F{row}*(B{row}/C{row})^2',uk,lv[area]["transformer_loss_kw"],lv[area]["load_flow_transformer_loading_pct"]])
    tr.append(["MAIN", "='Load Summary'!E7", SYSTEM["main_transformer_kva"], "=B6/C6*100", SYSTEM["main_transformer_p0_kw"], SYSTEM["main_transformer_pk_kw"], "=E6+F6*(B6/C6)^2", SYSTEM["main_transformer_uk_pct"], result["totals"]["main_transformer_loss_kw"],result["totals"]["iterative_main_transformer_loading_pct"]])
    cables = wb.create_sheet("Cable Checks")
    cables.append(["Feeder","Voltage V","Length km","P kW","Q kvar","Nominal current A","R Ω/km","X Ω/km","Drop V","Drop %","Ampacity screen A","Margin at nominal A","1 s conductor withstand kA","Fault screen kA","SC margin kA","Solved current A","Limitations"])
    for i,area in enumerate(sorted(areas),start=2):
        row_in = sorted(areas).index(area)+3
        cables.append([f"MV-{area}",6600,SYSTEM["routes_km"][area],f"='Load Summary'!C{row_in}",f"='Load Summary'!D{row_in}",f'=1000*SQRT(D{i}^2+E{i}^2)/(SQRT(3)*B{i})',SYSTEM["mv_cable_r_ohm_km_90c"],SYSTEM["mv_cable_x_ohm_km"],f'=SQRT(3)*F{i}*C{i}*(G{i}*D{i}/SQRT(D{i}^2+E{i}^2)+H{i}*E{i}/SQRT(D{i}^2+E{i}^2))',f'=I{i}/B{i}*100',SYSTEM["mv_cable_base_ampacity_a"],f'=K{i}-F{i}',SYSTEM["mv_cable_short_circuit_ka_1s"],result["fault_screening"]["mv_3ph_ka_at_6k6_bus"],f'=M{i}-N{i}',result["mv_feeders"][area]["load_flow_current_a"],"Prysmian reference; exact construction, corrections, screens and installation unverified"])
    for i,area in enumerate(sorted(areas),start=6):
        row_in = sorted(areas).index(area)+3
        cables.append([f"LV-{area}",400,SYSTEM["lv_route_m"][area]/1000,f"='Load Summary'!C{row_in}",f"='Load Summary'!D{row_in}",f'=1000*SQRT(D{i}^2+E{i}^2)/(SQRT(3)*B{i})',SYSTEM["lv_cable_r_ohm_km_90c"],SYSTEM["lv_cable_x_ohm_km"],f'=SQRT(3)*F{i}*C{i}*(G{i}*D{i}/SQRT(D{i}^2+E{i}^2)+H{i}*E{i}/SQRT(D{i}^2+E{i}^2))',f'=I{i}/B{i}*100',result["ampacity_sensitivity"]["soil_c_to_ampacity_a"]["55"],f'=K{i}-F{i}',cable_adiabatic_withstand_ka(SYSTEM["lv_cable_adiabatic_k_a_sqrt_s_per_mm2"],SYSTEM["lv_cable_size_mm2"],1.0),result["fault_screening"]["lv_3ph_ka_by_area"][area],f'=M{i}-N{i}',result["lv_feeders"][area]["load_flow_current_a"],"Nexans 4x50 buried reference 153 A at 20°C ground, 2.5 K·m/W, 0.7 m; 55°C soil value is sensitivity only, not IEC 60287; R90 temp-corrected from DC R20" ])
    faults = wb.create_sheet("Short Circuit")
    faults.append(["Location","Voltage V","Fault current kA","Method / input"])
    faults.append(["6.6 kV bus",6600,result["fault_screening"]["mv_3ph_ka_at_6k6_bus"],"Equivalent source + main transformer impedance; magnitude screening" ])
    for area in sorted(areas): faults.append([f"{area} LV bus",400,result["fault_screening"]["lv_3ph_ka_by_area"][area],"Source, main transformer, route feeder, local transformer and LV cable; complex screening" ])
    faults.append(["30 kV source 3-phase equivalent",30000,result["fault_screening"]["source_30kv_3ph_ka"],"250 MVA hypothetical source input; utility value required" ])
    faults.append(["6.6 kV earth fault resistive component",6600,SYSTEM["ner_fault_a"]/1000,"Provisional NER component; does not include cable charging" ])
    faults.append(["6.6 kV earth fault total estimate",6600,result["fault_screening"]["mv_earth_fault_total_a_est"]/1000,"NER resistive component plus estimated cable charging; transformer/switchgear capacitance excluded" ])
    starts = wb.create_sheet("Motor Starting")
    starts.append(["Area","Starting case","Motor start kVA","Area total kVA","Local transformer kVA","Local loading %","Main transformer loading %","Local LV bus V","Minimum LV bus V","Assumptions"])
    for area,cases in result["motor_starting"].items():
        local_rating = SYSTEM["central_transformer_kva"] if area == "CENTRAL" else SYSTEM["pad_transformer_kva"]
        for case_name,case in cases.items():
            local_v=case["load_flow_voltage_by_area_v"][area]["lv_v_ll"]
            min_v=min(x["lv_v_ll"] for x in case["load_flow_voltage_by_area_v"].values())
            starts.append([area,case_name,case["motor_start_kva"],case["area_start_kva"],local_rating,case["transformer_loading_pct"],case["main_transformer_loading_pct"],local_v,min_v,"One motor starts; start PF=0.30; DOL=6x FLA, controlled=3x FLA; constant-PQ voltage surrogate only"])
    earthing=wb.create_sheet("Earthing Screen")
    earthing.append(["Item","Value","Unit","Basis / limitation"])
    earthing.append(["NER resistance",result["fault_screening"]["ner_resistance_ohm"],"ohm","6.6 kV/√3 divided by assumed 10 A resistive component"])
    earthing.append(["NER resistive power",result["fault_screening"]["ner_resistive_duty_kw"],"kW","I²R at 10 A; duration and resistor rating unselected"])
    earthing.append(["NER energy at illustrative 10 s",result["fault_screening"]["ner_energy_kj_at_assumed_duration"],"kJ","Not a selected duty"])
    earthing.append(["Cable charging current estimate",result["fault_screening"]["mv_cable_capacitive_earth_fault_a_est"],"A","Prysmian cable data scaled to 6.6 kV and 4.35 km aggregate route; other system capacitance excluded"])
    earthing.append(["Total earth-fault magnitude estimate",result["fault_screening"]["mv_earth_fault_total_a_est"],"A","Vector sum of resistive and capacitive components only"])
    earthing.append(["Ground potential rise, Rg=1 ohm",result["fault_screening"]["mv_earth_fault_total_a_est"],"V","If × Rg; GPR only, not touch/step verification"])
    earthing.append(["Ground potential rise, Rg=5 ohm",result["fault_screening"]["mv_earth_fault_total_a_est"]*5,"V","If × Rg; GPR only, not touch/step verification"])
    voltage = wb.create_sheet("Voltage Profile")
    voltage.append(["Area","Main transformer drop %","MV feeder drop %","Local transformer drop %","LV feeder drop %","Estimated LV bus V","Estimated total drop %","Method note"])
    for row,area in enumerate(sorted(areas),start=2):
        mv_row = row
        lv_row = row + 4
        voltage.append([area,
          f"=100*('Transformer Sizing'!B6/'Transformer Sizing'!C6)*(('Transformer Sizing'!F6/'Transformer Sizing'!C6)*'Load Summary'!F7+SQRT(('Transformer Sizing'!H6/100)^2-('Transformer Sizing'!F6/'Transformer Sizing'!C6)^2)*SQRT(1-'Load Summary'!F7^2))",
          f"='Cable Checks'!J{mv_row}",
          f"=100*('Transformer Sizing'!B{row}/'Transformer Sizing'!C{row})*(('Transformer Sizing'!F{row}/'Transformer Sizing'!C{row})*'Load Summary'!F{row+1}+SQRT(('Transformer Sizing'!H{row}/100)^2-('Transformer Sizing'!F{row}/'Transformer Sizing'!C{row})^2)*SQRT(1-'Load Summary'!F{row+1}^2))",
          f"='Cable Checks'!J{lv_row}",
          f"=400*(1-SUM(B{row}:E{row})/100)",
          f"=SUM(B{row}:E{row})",
          "Approximate R/X regulation; nominal source voltage, balanced load; not a full iterative load flow" ])
    flow = wb.create_sheet("Iterative Load Flow")
    flow.append(["Area","LV bus V pu","LV bus V LL","Deviation from 400 V","Deviation %","Angle deg","Current A","Iterations","Method / boundary"])
    for area, row in sorted(result["iterative_load_flow"]["areas"].items()):
        flow.append([area,row["voltage_pu"],row["lv_v_ll"],row["deviation_from_nominal_v"],row["deviation_from_nominal_pct"],row["angle_deg"],row["current_a"],row["iterations"],result["iterative_load_flow"]["method"]])
    caps = wb.create_sheet("Ampacity Sensitivity")
    caps.append(["LV cable reference","Area","Nominal current A","Solved current A","Soil °C","Screened ampacity A","Margin at solved current A","Method / limit"])
    for area, row in sorted(lv.items()):
        for soil, amps in result["ampacity_sensitivity"]["soil_c_to_ampacity_a"].items():
            caps.append(["Nexans 4x50 mm² buried reference",area,row["current_a"],row["load_flow_current_a"],float(soil),amps,amps-row["load_flow_current_a"],result["ampacity_sensitivity"]["method"]])
    sources = wb.create_sheet("Sources and Limits")
    sources.append(["Reference/input","URL / evidence","Use / limitation"])
    sources.append(["Executive Decree 21-261, JORADP No.49 (2021)","https://joradp.dz/FTP/jo-francais/2021/F2021049.pdf","Arts. 50,53-55: scope threshold, 55°C Saharan design, fault and hazardous areas"])
    sources.append(["IEC 61936-1:2021","https://webstore.iec.ch/en/publication/69750","MV installation scope; catalogue only, full standard not locally available"])
    sources.append(["IEC 60909-0:2016","https://webstore.iec.ch/en/publication/24100","Short-circuit scope; simplified screening is not full clause-by-clause IEC verification"])
    sources.append(["IEC 60287-1-1:2023","https://webstore.iec.ch/en/publication/68118","Cable current rating framework; actual site inputs/vendor data required"])
    sources.append(["Prysmian 6.35/11 kV 3-core screened cable datasheet","https://nz.prysmian.com/sites/nz.prysmian.com/files/media/documents/copper-6-3511-kv-three-core-light-duty-screened-unarmoured.pdf","35 mm² Cu: R20 DC 0.524 Ω/km; R90 AC 0.668 Ω/km; X 0.125 Ω/km; 5 kA/1 s conductor withstand; installation ratings need correction"])
    sources.append(["Nexans 4x50 mm² IEC LV cable product page","https://www.nexans.ae/en/products/Energy-Cables/Infrastructure/Low-Voltage-Cables--%28IEC-Standards%29/IEC-LV%2C-XL26313/product~24050BXZOUB09BD0~.html","4x50 Cu XLPE/PVC; 153 A buried at reference ground 20°C, soil thermal resistivity 2.5 K·m/W, depth 0.7 m; R20 DC 0.387 Ω/km; no final SAWES ampacity claim"])
    sources.append(["Scenario assumptions","01_Project_Management/ASSUMPTIONS_REGISTER.md","Hypothetical loads/source/routes and equipment impedances"])
    for ws in wb.worksheets:
        ws.freeze_panes = "A4" if ws.title == "Design Basis" else ("A3" if ws.title == "Load Summary" else "A2")
        ws.sheet_view.showGridLines = False
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.page_setup.orientation = "landscape" if ws.max_column > 7 else "portrait"
        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.page_margins.left = 0.25; ws.page_margins.right = 0.25
        ws.page_margins.top = 0.35; ws.page_margins.bottom = 0.35
        for cell in ws[1]:
            cell.fill = PatternFill("solid", fgColor="17365D"); cell.font = Font(color="FFFFFF", bold=True, size=13)
        header_row = 3 if ws.title == "Design Basis" else (2 if ws.title in ("Load Summary",) else 1)
        for cell in ws[header_row]:
            cell.fill = PatternFill("solid", fgColor="D9EAF7"); cell.font = Font(bold=True, color="17365D")
            cell.alignment = Alignment(wrap_text=True, vertical="center")
        for col in ws.columns:
            letter = get_column_letter(col[0].column)
            maxlen=max((len(str(c.value or "")) for c in col if c.data_type != "f"),default=10)
            ws.column_dimensions[letter].width=min(max(maxlen+2,12),48)
        ws.auto_filter.ref = ws.dimensions
    for row in range(2, sources.max_row+1):
        cell = sources.cell(row,2)
        if isinstance(cell.value,str) and cell.value.startswith("http"):
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    loads.freeze_panes = "A2"
    for row in loads.iter_rows(min_row=2,min_col=8,max_col=10):
        for cell in row: cell.number_format="0.00"
    path = OUT / "SAWES_Electrical_Study.xlsx"
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"
    wb.save(path)

if __name__ == "__main__":
    data = run()
    print(json.dumps(data["totals"], indent=2))
    print(json.dumps(data["fault_screening"], indent=2))

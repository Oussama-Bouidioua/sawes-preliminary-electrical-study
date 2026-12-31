"""Transparent screening calculations with explicit SI units."""
from __future__ import annotations
import math
from collections import defaultdict
from .data import Load

SQRT3 = math.sqrt(3.0)


def load_power(load: Load, running: bool = True) -> tuple[float, float, float]:
    """Return P,Q,S in kW/kvar/kVA for one load item.

    Motor input P = shaft kW / efficiency. Q = P*tan(acos(pf)). Demand
    factor applies to the running quantity only.
    """
    if load.quantity_installed < 0 or load.quantity_running < 0 or load.quantity_running > load.quantity_installed:
        raise ValueError(f"Invalid quantities for {load.tag}")
    if not (0 < load.power_factor <= 1) or not (0 < load.efficiency <= 1):
        raise ValueError(f"Invalid pf/efficiency for {load.tag}")
    if not (0 <= load.demand_factor <= 1):
        raise ValueError(f"Invalid demand factor for {load.tag}")
    qty = load.quantity_running if running else load.quantity_installed
    factor = load.demand_factor if running else 1.0
    p_each = load.rated_kw / load.efficiency if load.motor else load.rated_kw
    p = qty * p_each * factor
    q = p * math.tan(math.acos(load.power_factor))
    return p, q, math.hypot(p, q)


def aggregate_loads(loads: list[Load]) -> dict[str, dict[str, float]]:
    result: dict[str, dict[str, float]] = defaultdict(lambda: {"connected_kw": 0.0, "running_kw": 0.0, "running_kvar": 0.0})
    for item in loads:
        connected_p, _, _ = load_power(item, running=False)
        run_p, run_q, _ = load_power(item, running=True)
        row = result[item.area]
        row["connected_kw"] += connected_p
        row["running_kw"] += run_p
        row["running_kvar"] += run_q
    for row in result.values():
        row["running_kva"] = math.hypot(row["running_kw"], row["running_kvar"])
        row["running_pf"] = row["running_kw"] / row["running_kva"] if row["running_kva"] else 1.0
    return dict(result)


def line_current_a(p_kw: float, q_kvar: float, voltage_v: float) -> float:
    if voltage_v <= 0:
        raise ValueError("Voltage must be positive")
    return 1000.0 * math.hypot(p_kw, q_kvar) / (SQRT3 * voltage_v)


def cable_drop_v(current_a: float, length_km: float, r_ohm_km: float, x_ohm_km: float, pf: float) -> float:
    """Approximate balanced 3-phase line-to-line drop; positive for lagging load."""
    if min(current_a, length_km, r_ohm_km, x_ohm_km) < 0 or not (0 < pf <= 1):
        raise ValueError("Cable inputs must be non-negative and pf in (0,1]")
    sin_phi = math.sqrt(max(0.0, 1.0 - pf * pf))
    return SQRT3 * current_a * length_km * (r_ohm_km * pf + x_ohm_km * sin_phi)


def transformer_impedance_ohm(v_ll_v: float, rating_kva: float, uk_pct: float) -> float:
    if min(v_ll_v, rating_kva, uk_pct) <= 0:
        raise ValueError("Transformer inputs must be positive")
    z_base = v_ll_v * v_ll_v / (rating_kva * 1000.0)
    return z_base * uk_pct / 100.0


def transformer_r_x_ohm(v_ll_v: float, rating_kva: float, uk_pct: float, pk_kw: float) -> complex:
    """Approximate transformer series impedance from uk and rated copper loss."""
    if min(v_ll_v, rating_kva, uk_pct, pk_kw) <= 0:
        raise ValueError("Transformer inputs must be positive")
    zpu = uk_pct / 100.0
    rpu = pk_kw / rating_kva
    if rpu >= zpu:
        raise ValueError("Copper-loss resistance must be below uk impedance")
    xpu = math.sqrt(zpu*zpu - rpu*rpu)
    zbase = v_ll_v*v_ll_v/(rating_kva*1000.0)
    return complex(rpu*zbase, xpu*zbase)


def transformer_drop_pct(load_kva: float, rating_kva: float, uk_pct: float, pk_kw: float, pf: float) -> float:
    """Approximate regulation drop using series R/X, lagging load, and load pu."""
    if not (0 <= load_kva) or rating_kva <= 0 or not (0 < pf <= 1):
        raise ValueError("Invalid transformer loading/power factor")
    zpu = uk_pct/100.0
    rpu = pk_kw/rating_kva
    if rpu >= zpu:
        raise ValueError("Copper-loss resistance must be below uk impedance")
    xpu = math.sqrt(zpu*zpu-rpu*rpu)
    sin_phi = math.sqrt(max(0.0,1.0-pf*pf))
    return 100.0*(load_kva/rating_kva)*(rpu*pf+xpu*sin_phi)


def short_circuit_3ph_ka(v_ll_v: float, z_total_ohm: float) -> float:
    if v_ll_v <= 0 or z_total_ohm <= 0:
        raise ValueError("Voltage and impedance must be positive")
    return v_ll_v / (SQRT3 * z_total_ohm) / 1000.0


def cable_adiabatic_withstand_ka(k_a_sqrt_s_per_mm2: float, section_mm2: float, time_s: float) -> float:
    """Adiabatic conductor withstand I = k*S/sqrt(t), returned in kA."""
    if min(k_a_sqrt_s_per_mm2, section_mm2, time_s) <= 0:
        raise ValueError("k, conductor section and clearing time must be positive")
    return k_a_sqrt_s_per_mm2 * section_mm2 / math.sqrt(time_s) / 1000.0


def motor_start_case(area_p_kw: float, area_q_kvar: float, motor_p_kw: float, motor_pf: float,
                     motor_efficiency: float, current_multiple: float, start_pf: float,
                     transformer_kva: float) -> dict[str, float]:
    """One motor starts while other area loads remain running; screening only."""
    if min(area_p_kw, area_q_kvar, motor_p_kw, current_multiple) < 0 or transformer_kva <= 0:
        raise ValueError("Motor-start inputs are outside valid range")
    if not (0 < motor_pf <= 1 and 0 < motor_efficiency <= 1 and 0 < start_pf <= 1):
        raise ValueError("Motor and start PF/efficiency must be in (0,1]")
    p_run = motor_p_kw/motor_efficiency
    q_run = p_run*math.tan(math.acos(motor_pf))
    s_run = p_run/motor_pf
    s_start = current_multiple*s_run
    p_start = s_start*start_pf
    q_start = s_start*math.sqrt(1-start_pf**2)
    p_total = area_p_kw-p_run+p_start
    q_total = area_q_kvar-q_run+q_start
    s_total = math.hypot(p_total,q_total)
    return {"motor_running_kva":s_run,"motor_start_kva":s_start,"area_start_kva":s_total,
            "transformer_loading_pct":100*s_total/transformer_kva,"area_start_kw":p_total,"area_start_kvar":q_total}


def transformer_loading_pct(demand_kva: float, rating_kva: float) -> float:
    if demand_kva < 0 or rating_kva <= 0:
        raise ValueError("Demand must be non-negative and rating positive")
    return 100.0 * demand_kva / rating_kva


def screened_buried_ampacity_a(reference_a: float, soil_c: float,
                               conductor_max_c: float = 90.0,
                               reference_soil_c: float = 20.0) -> float:
    """Very simple thermal-difference screen, not an IEC 60287 rating.

    Assumes unchanged soil thermal resistivity, burial depth, loading,
    geometry and all other reference conditions. It must not be used as a
    final cable rating.
    """
    if reference_a <= 0 or not (reference_soil_c < conductor_max_c) or not (soil_c < conductor_max_c):
        raise ValueError("Invalid ampacity-screen temperature inputs")
    return reference_a * math.sqrt((conductor_max_c-soil_c)/(conductor_max_c-reference_soil_c))


def radial_load_flow_pu(area_power_kva: dict[str, tuple[float, float]],
                        routes_km: dict[str, float], lv_routes_m: dict[str, float],
                        system: dict, max_iterations: int = 100,
                        tolerance_pu: float = 1e-10) -> dict:
    """Balanced positive-sequence radial backward/forward sweep.

    Constant-PQ aggregated LV loads and series impedances only. Transformer
    P0 is omitted from the solved bus voltage and included separately in the
    loss ledger; saturation, shunt branches, taps and phase imbalance omitted.
    """
    sbase_va = system["main_transformer_kva"] * 1000.0
    vbase_mv = system["mv_voltage_kv"] * 1000.0
    zbase_mv = vbase_mv*vbase_mv/sbase_va
    zbase_lv = system["lv_voltage_v"]**2/sbase_va
    zsource_mag_mv = (system["source_voltage_kv"]**2/system["source_fault_mva_3ph"])*(system["mv_voltage_kv"]/system["source_voltage_kv"])**2
    xr = system["source_xr"]
    zsource = complex(zsource_mag_mv/math.sqrt(1+xr*xr), zsource_mag_mv*xr/math.sqrt(1+xr*xr))/zbase_mv
    zmain = transformer_r_x_ohm(vbase_mv, system["main_transformer_kva"], system["main_transformer_uk_pct"], system["main_transformer_pk_kw"])/zbase_mv
    common_z = zsource + zmain
    branch_z = {}
    branch_s = {}
    for area, (p_kw, q_kvar) in area_power_kva.items():
        central = area == "CENTRAL"
        rating = system["central_transformer_kva"] if central else system["pad_transformer_kva"]
        uk = system["central_transformer_uk_pct"] if central else system["pad_transformer_uk_pct"]
        pk = system["central_transformer_pk_kw"] if central else system["pad_transformer_pk_kw"]
        ztr_lv = transformer_r_x_ohm(system["lv_voltage_v"], rating, uk, pk)
        ztr_mv_pu = ztr_lv * (vbase_mv/system["lv_voltage_v"])**2 / zbase_mv
        zmv = complex(system["mv_cable_r_ohm_km_90c"],system["mv_cable_x_ohm_km"])*routes_km[area]/zbase_mv
        zlv = complex(system["lv_cable_r_ohm_km_90c"],system["lv_cable_x_ohm_km"])*(lv_routes_m[area]/1000)/zbase_lv
        branch_z[area] = zmv + ztr_mv_pu + zlv
        branch_s[area] = complex(p_kw, q_kvar)/sbase_va*1000 # kW/kVA to pu
    volts = {area: 1+0j for area in branch_s}
    source_v = 1+0j
    for iteration in range(1, max_iterations+1):
        currents = {area: (branch_s[area]/volts[area]).conjugate() for area in volts}
        common_i = sum(currents.values())
        source_v = 1 - common_z*common_i
        updated = {area: source_v-branch_z[area]*currents[area] for area in volts}
        error = max(abs(updated[a]-volts[a]) for a in volts)
        volts = updated
        if error < tolerance_pu:
            break
    else:
        raise RuntimeError("Radial load flow did not converge")
    rows = {}
    for area, v in volts.items():
        i = (branch_s[area]/v).conjugate()
        v_ll = abs(v)*system["lv_voltage_v"]
        rows[area] = {"voltage_pu": abs(v), "lv_v_ll": abs(v)*system["lv_voltage_v"],
                      "deviation_from_nominal_v": v_ll-system["lv_voltage_v"],
                      "deviation_from_nominal_pct": 100.0*(v_ll-system["lv_voltage_v"])/system["lv_voltage_v"],
                      "angle_deg": math.degrees(math.atan2(v.imag,v.real)),
                      "current_a": abs(i)*sbase_va/(math.sqrt(3)*system["lv_voltage_v"]),
                      "iterations": iteration}
    return {"areas": rows, "branch_current_pu": {area:abs((branch_s[area]/volts[area]).conjugate()) for area in volts},
            "common_current_pu": abs(sum((branch_s[area]/volts[area]).conjugate() for area in volts)),
            "source_voltage_pu": abs(source_v), "iterations": iteration,
            "method": "balanced positive-sequence constant-PQ backward/forward sweep; series impedances only"}

"""Input assumptions for the hypothetical SAWES scenario.

Motor powers are shaft output ratings. Other listed powers are electrical input.
Standby items are included in connected load but excluded from simultaneous
running demand. Demand factors are explicit assumptions, not hidden diversity.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Load:
    tag: str
    area: str
    description: str
    quantity_installed: int
    quantity_running: int
    rated_kw: float
    voltage_v: int
    power_factor: float
    efficiency: float = 1.0
    demand_factor: float = 1.0
    motor: bool = False
    essential: bool = False
    note: str = ""


def _pad_loads(pad: str) -> list[Load]:
    return [
        Load(f"{pad}-WHCP", pad, "Wellhead controls and instrument panels", 3, 3, 1.0, 400, .90, demand_factor=.70, essential=True, note="Aggregate per three wellheads; diversified controls, not actuator simultaneous start"),
        Load(f"{pad}-CIP", pad, "Chemical injection pump set", 2, 1, 2.2, 400, .82, .86, motor=True, essential=True, note="One duty plus one standby; 2.2 kW shaft rating"),
        Load(f"{pad}-IAC", pad, "Instrument air compressor set", 2, 1, 5.5, 400, .84, .88, motor=True, essential=True, note="One duty plus one standby; 5.5 kW shaft rating"),
        Load(f"{pad}-HVAC", pad, "Electrical/control shelter HVAC", 2, 1, 7.5, 400, .88, .90, motor=True, essential=True, note="One duty plus one standby; hot-climate vendor rating is a design requirement"),
        Load(f"{pad}-LGT", pad, "Area and task lighting", 1, 1, 4.0, 230, .95, essential=True),
        Load(f"{pad}-HTR", pad, "Instrument/shelter heat tracing", 1, 1, 6.0, 230, 1.0, essential=True, note="Provisional heat-trace allowance; confirm actual winter/minimum temperature"),
        Load(f"{pad}-SOCK", pad, "Maintenance socket outlets", 1, 1, 8.0, 230, .90, demand_factor=.30, note="Demand factor 0.30 assumed for intermittent use"),
        Load(f"{pad}-FGS", pad, "Fire and gas / telecom panels", 1, 1, 1.2, 230, .90, essential=True),
    ]


LOADS = [*_pad_loads("PAD-01"), *_pad_loads("PAD-02"), *_pad_loads("PAD-03"),
    Load("CPF-HVAC", "CENTRAL", "Central control shelter HVAC set", 2, 1, 15.0, 400, .88, .90, motor=True, essential=True, note="One duty plus one standby"),
    Load("CPF-WTR", "CENTRAL", "Utility water pump set", 2, 1, 7.5, 400, .84, .88, motor=True, note="One duty plus one standby; non-process utility assumption"),
    Load("CPF-UPS", "CENTRAL", "UPS and DC system input allowance", 1, 1, 5.0, 400, .95, demand_factor=1.0, essential=True, note="Input allowance, not UPS output rating; conversion losses not vendor verified"),
    Load("CPF-LGT", "CENTRAL", "Building and perimeter lighting", 1, 1, 8.0, 230, .95, essential=True),
    Load("CPF-SOCK", "CENTRAL", "Maintenance socket outlets", 1, 1, 12.0, 230, .90, demand_factor=.30),
    Load("CPF-CTRL", "CENTRAL", "Control/network/telecom allowance", 1, 1, 4.0, 230, .90, essential=True),
]

SYSTEM = {
    "frequency_hz": 50,
    "source_voltage_kv": 30.0,
    "mv_voltage_kv": 6.6,
    "lv_voltage_v": 400,
    "design_ambient_c": 55.0,
    "source_fault_mva_3ph": 250.0,
    "source_xr": 10.0,
    "main_transformer_kva": 250.0,
    "main_transformer_uk_pct": 6.0,
    "main_transformer_p0_kw": 0.65,
    "main_transformer_pk_kw": 3.25,
    "pad_transformer_kva": 63.0,
    "pad_transformer_uk_pct": 4.0,
    "pad_transformer_p0_kw": 0.18,
    "pad_transformer_pk_kw": 1.15,
    "central_transformer_kva": 100.0,
    "central_transformer_uk_pct": 4.0,
    "central_transformer_p0_kw": 0.27,
    "central_transformer_pk_kw": 1.75,
    "ner_fault_a": 10.0,
    "main_transformer_vector_group": "Dyn11",
    "local_transformer_vector_group": "Dyn11",
    "routes_km": {"PAD-01": 0.8, "PAD-02": 1.4, "PAD-03": 2.0, "CENTRAL": 0.15},
    "mv_cable_r_ohm_km_90c": 0.668,
    "mv_cable_x_ohm_km": 0.12,
    "mv_cable_size_mm2": 35,
    # Nexans publishes 0.387 ohm/km DC resistance at 20 C. Temperature
    # correction to 90 C is a screening approximation, not AC vendor data.
    "lv_cable_r_ohm_km_90c": 0.4935,
    "lv_cable_x_ohm_km": 0.08,
    "lv_cable_size_mm2": 50,
    "lv_route_m": {"PAD-01": 80, "PAD-02": 80, "PAD-03": 80, "CENTRAL": 60},
    "lv_cable_base_ampacity_a_ground20c": 153.0,
    "lv_soil_reference_c": 20.0,
    "lv_soil_screen_c": [20.0, 30.0, 40.0, 50.0, 55.0],
    "mv_cable_base_ampacity_a": 145.0,
    "mv_cable_ampacity_correction": 1.0,
    "mv_cable_short_circuit_ka_1s": 5.0,
    "lv_cable_adiabatic_k_a_sqrt_s_per_mm2": 143.0,
    "mv_cable_capacitance_uF_km": 0.231,
    "mv_cable_charging_current_a_phase_km_at_6_35kv": 0.461,
    "ner_duration_s_assumed_for_energy_screen": 10.0,
}

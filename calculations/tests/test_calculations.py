import math
import unittest
from sawes.calculations import (aggregate_loads, cable_drop_v, line_current_a,
    load_power, short_circuit_3ph_ka, transformer_impedance_ohm,
    transformer_r_x_ohm, transformer_drop_pct, cable_adiabatic_withstand_ka,
    motor_start_case)
from sawes.calculations import radial_load_flow_pu, screened_buried_ampacity_a
from sawes.data import SYSTEM
from sawes.data import LOADS, Load


class CalculationTests(unittest.TestCase):
    def test_motor_duty_standby_demand_counts_one_running_unit(self):
        motor = Load("M", "A", "motor", 2, 1, 5.5, 400, .84, .88, motor=True)
        p, q, s = load_power(motor)
        self.assertAlmostEqual(p, 5.5 / .88)
        self.assertAlmostEqual(q, p * math.tan(math.acos(.84)))
        self.assertAlmostEqual(s, p / .84)
        connected_p, _, _ = load_power(motor, running=False)
        self.assertAlmostEqual(connected_p, 2 * p)

    def test_project_aggregation_contains_three_pads_and_central(self):
        totals = aggregate_loads(LOADS)
        self.assertEqual(set(totals), {"PAD-01", "PAD-02", "PAD-03", "CENTRAL"})
        self.assertAlmostEqual(totals["PAD-01"]["running_kw"], totals["PAD-02"]["running_kw"])
        self.assertGreater(sum(x["running_kw"] for x in totals.values()), 100)
        self.assertGreater(sum(x["running_kva"] for x in totals.values()), 100)

    def test_three_phase_current_and_cable_drop(self):
        self.assertAlmostEqual(line_current_a(100, 0, 400), 144.3375673, places=5)
        drop = cable_drop_v(100, .1, .4, .08, .8)
        self.assertAlmostEqual(drop, math.sqrt(3) * 100 * .1 * (.4*.8 + .08*.6))

    def test_transformer_impedance_and_fault(self):
        z = transformer_impedance_ohm(6600, 250, 6)
        self.assertAlmostEqual(z, 10.4544, places=3)
        self.assertAlmostEqual(short_circuit_3ph_ka(6600, z), .3646, places=3)

    def test_transformer_r_x_reconstructs_uk_and_regulation_is_positive(self):
        z = transformer_r_x_ohm(6600, 250, 6, 3.25)
        self.assertAlmostEqual(abs(z) / (6600**2 / 250000), .06)
        self.assertGreater(z.real, 0)
        self.assertGreater(z.imag, 0)
        self.assertGreater(transformer_drop_pct(160, 250, 6, 3.25, .91), 0)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            line_current_a(10, 0, 0)
        with self.assertRaises(ValueError):
            cable_drop_v(10, 1, .5, .1, 1.1)
        bad = Load("BAD", "A", "bad", 1, 1, 5, 400, 0)
        with self.assertRaises(ValueError):
            load_power(bad)

    def test_cable_adiabatic_withstand_and_sensitivity(self):
        self.assertAlmostEqual(cable_adiabatic_withstand_ka(143, 50, 1), 7.15)
        self.assertAlmostEqual(cable_adiabatic_withstand_ka(143, 50, 4), 3.575)
        self.assertGreater(cable_adiabatic_withstand_ka(143, 50, 1), cable_adiabatic_withstand_ka(143, 50, 4))

    def test_motor_start_sensitivity(self):
        dol = motor_start_case(32.84,14.40,5.5,.84,.88,6,.30,63)
        soft = motor_start_case(32.84,14.40,5.5,.84,.88,3,.30,63)
        self.assertGreater(dol["area_start_kva"], soft["area_start_kva"])
        self.assertGreater(dol["transformer_loading_pct"], soft["transformer_loading_pct"])

    def test_buried_ampacity_temperature_screen(self):
        self.assertAlmostEqual(screened_buried_ampacity_a(153,20),153)
        self.assertAlmostEqual(screened_buried_ampacity_a(153,55),108.1873375,places=5)
        self.assertGreater(screened_buried_ampacity_a(153,40),screened_buried_ampacity_a(153,55))

    def test_radial_constant_power_load_flow_converges_and_has_expected_order(self):
        areas=aggregate_loads(LOADS)
        flow=radial_load_flow_pu({a:(r["running_kw"],r["running_kvar"]) for a,r in areas.items()},SYSTEM["routes_km"],SYSTEM["lv_route_m"],SYSTEM)
        self.assertLess(flow["iterations"],100)
        self.assertGreater(flow["areas"]["CENTRAL"]["lv_v_ll"],flow["areas"]["PAD-03"]["lv_v_ll"])
        self.assertTrue(370 < flow["areas"]["PAD-03"]["lv_v_ll"] < 390)
        for row in flow["areas"].values():
            expected = row["lv_v_ll"] - SYSTEM["lv_voltage_v"]
            self.assertAlmostEqual(row["deviation_from_nominal_v"], expected)
            self.assertAlmostEqual(row["deviation_from_nominal_pct"], 100 * expected / SYSTEM["lv_voltage_v"])
        for row in flow["areas"].values():
            expected = row["lv_v_ll"] - SYSTEM["lv_voltage_v"]
            self.assertAlmostEqual(row["deviation_from_nominal_v"], expected)
            self.assertAlmostEqual(row["deviation_from_nominal_pct"], 100 * expected / SYSTEM["lv_voltage_v"])


if __name__ == "__main__":
    unittest.main()

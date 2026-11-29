import unittest
from research.one_time_field.dynamical_metric import (
    periodic_scalar_field, solve_dynamical_metric, experiment_5_emergence,
    experiment_6_source_response, experiment_7_grid_refinement,
    experiment_8_initial_state_stability, experiment_9_fixed_vs_dynamic,
    experiment_10_parameter_sensitivity,
)


class DynamicalMetricExperimentsTests(unittest.TestCase):
    def test_zero_coupling_has_flat_minimum(self):
        f=periodic_scalar_field(6)
        r=solve_dynamical_metric(f,coupling=0.0)
        self.assertTrue(r["converged"])
        self.assertLess(r["residual"],1e-7)
        self.assertLess(max(abs(v) for p in r["sigma"] for line in p for v in line),1e-7)

    def test_nonzero_source_generates_nonzero_conformal_response(self):
        r=experiment_5_emergence(n=6)
        self.assertTrue(r["converged"],r)
        self.assertGreater(r["mean_abs_sigma"],0.0)
        self.assertLess(r["residual"],1e-6)

    def test_response_to_coupling(self):
        rows=experiment_6_source_response((0.0,0.5,1.0),n=6)
        self.assertTrue(all(r["converged"] for r in rows),rows)
        self.assertAlmostEqual(rows[0]["mean_abs_sigma"],0.0,places=7)
        self.assertLess(rows[1]["mean_abs_sigma"],rows[2]["mean_abs_sigma"])

    def test_refinement_runs_and_converges(self):
        rows=experiment_7_grid_refinement((6,8))
        self.assertTrue(all(r["converged"] for r in rows),rows)

    def test_initial_state_stability(self):
        r=experiment_8_initial_state_stability(6)
        self.assertTrue(r["both_converged"],r)
        self.assertLess(r["solution_rms_difference"],1e-5)

    def test_dynamic_relaxation_lowers_energy(self):
        r=experiment_9_fixed_vs_dynamic(6)
        self.assertTrue(r["converged"],r)
        self.assertGreater(r["energy_reduction"],0.0)

    def test_parameter_sensitivity_sweep(self):
        rows=experiment_10_parameter_sensitivity((1.0,),(0.5,1.0),n=6)
        self.assertEqual(len(rows),2)
        self.assertTrue(all(r["converged"] for r in rows),rows)

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            solve_dynamical_metric(periodic_scalar_field(6),kappa=0.0)


if __name__=="__main__":
    unittest.main()

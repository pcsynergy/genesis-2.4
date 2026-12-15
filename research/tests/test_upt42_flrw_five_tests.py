"""UPT-42 five-test audit of homogeneous scalar-driven FLRW backreaction."""
import math
import unittest

from research.one_time_field.cosmological_evolution import evolve_cosmology
from research.one_time_field.flrw_curved import (
    energy_density_pressure_flrw, on_shell_accelerations_flrw,
)
from research.one_time_field.lorentz_covariant import CovariantParameters


class TestUPT42FiveFLRWTests(unittest.TestCase):
    def setUp(self):
        self.params = CovariantParameters(
            field_mass=0.55, clock_kinetic=1.1,
            clock_mass_squared=0.65, coupling=0.035,
        )
        self.initial = dict(
            scale_factor_0=1.0, phi_0=0.42, clock_0=0.24,
            phi_dot_0=0.11, clock_dot_0=0.07,
            duration=1.0, steps=500,
        )

    def test_1_time_varying_fields_drive_friedmann_metric_response(self):
        rows = evolve_cosmology(self.params, **self.initial)
        self.assertNotAlmostEqual(rows[0]["phi"], rows[-1]["phi"], places=7)
        self.assertGreater(
            max(r["hubble"] for r in rows) - min(r["hubble"] for r in rows),
            1e-7,
        )
        self.assertTrue(all(r["scale_factor"] > 0 for r in rows))
        self.assertLess(max(abs(r["friedmann_residual"]) for r in rows), 2e-7)

    def test_2_relational_coupling_changes_source_response(self):
        coupled = evolve_cosmology(self.params, **self.initial)
        uncoupled_params = CovariantParameters(
            field_mass=self.params.field_mass,
            clock_kinetic=self.params.clock_kinetic,
            clock_mass_squared=self.params.clock_mass_squared,
            coupling=0.0,
        )
        uncoupled = evolve_cosmology(uncoupled_params, **self.initial)
        difference = abs(coupled[-1]["scale_factor"] - uncoupled[-1]["scale_factor"])
        difference += abs(coupled[-1]["phi"] - uncoupled[-1]["phi"])
        self.assertGreater(difference, 1e-9)

    def test_3_rk4_grid_refinement_converges(self):
        coarse = evolve_cosmology(self.params, **{**self.initial, "steps": 100})[-1]
        medium = evolve_cosmology(self.params, **{**self.initial, "steps": 200})[-1]
        reference = evolve_cosmology(self.params, **{**self.initial, "steps": 1600})[-1]
        keys = ("scale_factor", "hubble", "phi", "phi_dot", "clock", "clock_dot")
        err_coarse = max(abs(coarse[k] - reference[k]) for k in keys)
        err_medium = max(abs(medium[k] - reference[k]) for k in keys)
        self.assertGreater(err_coarse, 0.0)
        self.assertLess(err_medium, err_coarse)
        self.assertLess(err_medium, 0.4 * err_coarse)

    def test_4_initial_condition_perturbations_remain_regular(self):
        cases = (
            {"phi_0": 0.35, "clock_0": 0.24},
            {"phi_0": 0.42, "clock_0": 0.30},
            {"phi_0": 0.48, "clock_0": 0.18},
        )
        for change in cases:
            with self.subTest(change=change):
                rows = evolve_cosmology(self.params, **{**self.initial, **change})
                self.assertTrue(all(math.isfinite(r["scale_factor"]) for r in rows))
                self.assertTrue(all(r["scale_factor"] > 0 for r in rows))
                self.assertLess(
                    max(abs(r["friedmann_residual"]) for r in rows), 2e-7
                )

    def test_5_dynamic_geometry_differs_from_fixed_h_background(self):
        rows = evolve_cosmology(self.params, **self.initial)
        rho0, _ = energy_density_pressure_flrw(
            self.initial["phi_0"], self.initial["clock_0"],
            self.initial["phi_dot_0"], self.initial["clock_dot_0"], self.params
        )
        h0 = math.sqrt(rho0 / 3.0)
        # Fixed-background comparator: same initial H, but H is held constant.
        phi, clock = self.initial["phi_0"], self.initial["clock_0"]
        phi_dot, clock_dot = self.initial["phi_dot_0"], self.initial["clock_dot_0"]
        dt = self.initial["duration"] / self.initial["steps"]
        for _ in range(self.initial["steps"]):
            def rhs(y):
                p, pd, t, td = y
                pdd, tdd = on_shell_accelerations_flrw(
                    p, t, pd, td, h0, self.params
                )
                return (pd, pdd, td, tdd)
            y = (phi, phi_dot, clock, clock_dot)
            k1 = rhs(y)
            k2 = rhs(tuple(y[i] + 0.5*dt*k1[i] for i in range(4)))
            k3 = rhs(tuple(y[i] + 0.5*dt*k2[i] for i in range(4)))
            k4 = rhs(tuple(y[i] + dt*k3[i] for i in range(4)))
            y = tuple(y[i] + dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6.0
                      for i in range(4))
            phi, phi_dot, clock, clock_dot = y
        fixed_a = math.exp(h0 * self.initial["duration"])
        self.assertGreater(abs(rows[-1]["scale_factor"] - fixed_a), 1e-7)
        self.assertTrue(math.isfinite(phi + clock))


if __name__ == "__main__":
    unittest.main()

import unittest
from research.one_time_field.upt35_constraint_hierarchy import (
    audit_constraint_hierarchy, global_constraint_projector,
    local_constraint_projector,
)


class UPT35ConstraintHierarchyTests(unittest.TestCase):
    def test_local_constraints_are_stronger_than_global_constraint(self):
        r = audit_constraint_hierarchy()
        self.assertEqual(r["dimension_gap"], r["block_count"]-1)
        self.assertTrue(r["local_constraints_imply_global"])
        self.assertFalse(r["global_constraint_implies_local"])

    def test_projector_traces_match_manifold_dimensions(self):
        r = audit_constraint_hierarchy()
        self.assertAlmostEqual(r["local_projector_trace"],
                               r["local_manifold_dimension"], places=12)
        self.assertAlmostEqual(r["global_projector_trace"],
                               r["global_sphere_dimension"], places=12)

    def test_norm_transfer_is_global_tangent_but_not_local_tangent(self):
        r = audit_constraint_hierarchy()
        self.assertAlmostEqual(r["global_tangent_transfer_residual"], 0.0, places=12)
        self.assertGreater(r["global_vs_local_projector_transfer_gap"], 0.1)
        self.assertGreater(abs(r["local_radial_rates_for_transfer"][0]), 0.1)
        self.assertGreater(abs(r["local_radial_rates_for_transfer"][1]), 0.1)

    def test_local_and_global_projectors_are_symmetric_idempotent(self):
        blocks=((1.0,0.0,0.0),(0.0,1.0,0.0),(0.0,0.0,1.0))
        for p in (local_constraint_projector(blocks),
                  global_constraint_projector(blocks)):
            n=len(p)
            for i in range(n):
                for j in range(n):
                    self.assertAlmostEqual(p[i][j],p[j][i],places=12)
                    self.assertAlmostEqual(
                        sum(p[i][k]*p[k][j] for k in range(n)),
                        p[i][j],places=12)

    def test_invalid_blocks_rejected(self):
        with self.assertRaises(ValueError):
            audit_constraint_hierarchy(((1.0,0.0),(0.0,0.0)))
        with self.assertRaises(ValueError):
            audit_constraint_hierarchy(((1.0,0.0),(0.0,1.0,0.0)))


if __name__ == "__main__":
    unittest.main()

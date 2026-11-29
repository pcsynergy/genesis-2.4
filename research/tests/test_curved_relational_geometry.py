import unittest
from math import pi
from research.one_time_field.curved_relational_geometry import (
    conformal_factor, conformal_metric, sample_field,
    curved_relational_energy_2d, laplace_beltrami_conformal_2d,
    gaussian_curvature_conformal_2d, curved_refinement_2d,
)


class CurvedRelationalGeometryTests(unittest.TestCase):
    def setUp(self):
        self.n=24
        self.length=2*pi
        self.c=((1.0,0.2),(0.2,1.4))
        self.fields=(sample_field(self.n,self.length,1.0),
                     sample_field(self.n,self.length,0.5,1,2))

    def test_conformal_metric_positive_diagonal(self):
        for row in conformal_metric(self.n,self.length,0.25):
            for xx,xy,yy in row:
                self.assertGreater(xx,0)
                self.assertEqual(xy,0)
                self.assertAlmostEqual(xx,yy)

    def test_curvature_changes_sign_and_mean_small(self):
        k=gaussian_curvature_conformal_2d(64,self.length,0.2)
        self.assertGreater(max(max(row) for row in k),0)
        self.assertLess(min(min(row) for row in k),0)
        # Gauss-Bonnet constrains the area-weighted integral, not the
        # unweighted arithmetic mean of samples on a nonuniform metric.
        from math import exp
        sigma=conformal_factor(64,self.length,0.2)
        area_integral=sum(sum(k[i][j]*exp(2*sigma[i][j]) for j in range(64))
                          for i in range(64))
        self.assertAlmostEqual(area_integral,0.0,delta=2.0)

    def test_2d_conformal_energy_cancellation(self):
        flat=curved_relational_energy_2d(self.fields,self.c,self.length,epsilon=0)
        curved=curved_relational_energy_2d(self.fields,self.c,self.length,epsilon=0.3)
        self.assertAlmostEqual(flat,curved,places=12)

    def test_constant_field_laplace_beltrami_zero(self):
        field=tuple(tuple(3.0 for _ in range(self.n)) for _ in range(self.n))
        lap=laplace_beltrami_conformal_2d(field,self.length,0.3)
        self.assertTrue(all(abs(v)<1e-12 for row in lap for v in row))

    def test_curved_operator_second_order_convergence(self):
        rows=curved_refinement_2d(counts=(16,32,64))
        errors=[r["relative_operator_error"] for r in rows]
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])),errors)
        self.assertGreater(errors[1]/errors[2],3.5)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): conformal_factor(4,self.length)
        with self.assertRaises(ValueError): sample_field(16,self.length,mode_x=8,mode_y=0)


if __name__=="__main__":
    unittest.main()

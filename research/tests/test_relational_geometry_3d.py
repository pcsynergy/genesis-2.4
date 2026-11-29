import unittest
from math import pi
from research.one_time_field.relational_geometry_3d import (
    conformal_factor_3d, conformal_metric_3d, sample_field_3d,
    laplace_beltrami_conformal_3d, scalar_curvature_conformal_3d,
    relational_energy_3d, coupled_operator_3d, refinement_3d,
)


class RelationalGeometry3DTests(unittest.TestCase):
    def setUp(self):
        self.n=12
        self.length=2*pi
        self.field=sample_field_3d(self.n)
        self.fields=(self.field,sample_field_3d(self.n,0.4,(1,2,1)))
        self.c=((1.0,0.2),(0.2,1.3))

    def test_metric_positive_and_diagonal(self):
        for p in conformal_metric_3d(self.n):
            for line in p:
                for xx,xy,xz,yy,yz,zz in line:
                    self.assertGreater(xx,0)
                    self.assertEqual((xy,xz,yz),(0,0,0))
                    self.assertAlmostEqual(xx,yy)
                    self.assertAlmostEqual(xx,zz)

    def test_flat_limit_laplace_matches_periodic_discrete_operator(self):
        lap=laplace_beltrami_conformal_3d(self.field,self.length,0.0)
        self.assertTrue(all(abs(v)<1e-12 for p in lap for line in p for v in line)
                        is False)
        constant=tuple(tuple(tuple(2.0 for _ in range(self.n)) for _ in range(self.n))
                       for _ in range(self.n))
        zero=laplace_beltrami_conformal_3d(constant,self.length,0.0)
        self.assertTrue(all(abs(v)<1e-12 for p in zero for line in p for v in line))

    def test_flat_curvature_is_zero_and_curved_curvature_nontrivial(self):
        flat=scalar_curvature_conformal_3d(12,self.length,0.0)
        curved=scalar_curvature_conformal_3d(12,self.length,0.15)
        self.assertTrue(all(abs(v)<1e-12 for p in flat for line in p for v in line))
        vals=[v for p in curved for line in p for v in line]
        self.assertLess(min(vals),0)
        self.assertGreater(max(vals),0)

    def test_energy_flat_limit_and_positive_diagonal_coupling(self):
        e0=relational_energy_3d(self.fields,self.c,self.length,0.0)
        e1=relational_energy_3d(self.fields,self.c,self.length,0.2)
        self.assertGreater(e0,0)
        self.assertGreater(e1,0)
        self.assertAlmostEqual(e0,relational_energy_3d(self.fields,self.c,self.length,0.0))

    def test_coupled_operator_sector_count_and_constant_null_mode(self):
        op=coupled_operator_3d(self.fields,self.c,self.length)
        self.assertEqual(len(op),2)
        constant=tuple(tuple(tuple(1.0 for _ in range(self.n)) for _ in range(self.n))
                       for _ in range(self.n))
        zero=coupled_operator_3d((constant,),((1.0,),),self.length)
        self.assertTrue(all(abs(v)<1e-12 for p in zero[0] for line in p for v in line))

    def test_second_order_refinement(self):
        rows=refinement_3d((12,24,48))
        errors=[r["relative_operator_error"] for r in rows]
        self.assertTrue(errors[0]>errors[1]>errors[2],errors)
        self.assertGreater(errors[1]/errors[2],3.0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            conformal_factor_3d(4)
        with self.assertRaises(ValueError):
            sample_field_3d(12,modes=(0,0,0))


if __name__=="__main__":
    unittest.main()

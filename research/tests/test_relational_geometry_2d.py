import unittest
from research.one_time_field.relational_geometry_2d import (
    continuum_energy_2d, discrete_operator_2d, graph_relational_energy_2d,
    periodic_square_lattice, refinement_2d, sampled_plane_wave,
)


class RelationalGeometry2DTests(unittest.TestCase):
    def setUp(self):
        self.length=2.0*3.141592653589793
        self.amps=(1.0,0.6)
        self.coupling=((1.0,0.25),(0.25,1.5))

    def test_periodic_square_has_four_neighbors(self):
        grid,dx=periodic_square_lattice(16,self.length)
        self.assertEqual(len(grid),16)
        self.assertEqual(len(grid[0]),16)
        self.assertEqual(len(grid[0][0]),4)
        self.assertAlmostEqual(dx,self.length/16)

    def test_energy_second_order_convergence(self):
        rows=refinement_2d(counts=(16,32,64))
        errors=[r["relative_energy_error"] for r in rows]
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])),errors)
        self.assertGreater(errors[1]/errors[2],3.5)

    def test_operator_second_order_convergence(self):
        rows=refinement_2d(counts=(16,32,64))
        errors=[r["relative_operator_error"] for r in rows]
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])),errors)
        self.assertGreater(errors[1]/errors[2],3.5)

    def test_mode_swap_isotropic(self):
        n=32
        fxy=sampled_plane_wave(n,self.length,self.amps,2,1)
        fyx=sampled_plane_wave(n,self.length,self.amps,1,2)
        self.assertAlmostEqual(graph_relational_energy_2d(fxy,self.coupling),
                               graph_relational_energy_2d(fyx,self.coupling),places=10)

    def test_discrete_gradient_normalization(self):
        n=12
        fields=[list(map(list,f)) for f in sampled_plane_wave(n,self.length,self.amps)]
        eps,a,i,j=1e-6,1,3,4
        plus=[[row[:] for row in f] for f in fields]
        minus=[[row[:] for row in f] for f in fields]
        plus[a][i][j]+=eps
        minus[a][i][j]-=eps
        numeric=(graph_relational_energy_2d(plus,self.coupling)
                 -graph_relational_energy_2d(minus,self.coupling))/(2*eps)
        op=discrete_operator_2d(fields,self.coupling,self.length)
        h=self.length/n
        self.assertAlmostEqual(numeric,h*h*op[a][i][j],places=7)

    def test_exact_energy_and_invalid_inputs(self):
        self.assertGreater(continuum_energy_2d(self.amps,self.coupling,self.length),0)
        with self.assertRaises(ValueError): periodic_square_lattice(4,self.length)
        with self.assertRaises(ValueError): sampled_plane_wave(16,self.length,self.amps,8,0)
        with self.assertRaises(ValueError): graph_relational_energy_2d((),self.coupling)


if __name__=="__main__":
    unittest.main()

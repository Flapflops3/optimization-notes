import unittest, random
import numpy as np
from optimization import genetic_tsp, particle_search, wolf_search, sine_search, beetle_search, polar_search

class OptimizationTests(unittest.TestCase):
    def setUp(self):
        random.seed(7); np.random.seed(7)

    def test_wolf_returns_vector_and_matching_score(self):
        x,y=wolf_search.grey_wolf_optimization(-2,2,2,10,30)
        self.assertEqual(len(x),2)
        self.assertTrue(all(-2<=a<=2 for a in x))
        self.assertAlmostEqual(y,wolf_search.rosenbrock_function(x))

    def test_genetic_elite_does_not_mutate(self):
        ga=genetic_tsp.TSPGeneticAlgorithm(np.array([[0,0],[1,0],[1,1],[0,1]]),6,1,1,20)
        population=[[0,1,2,3],[0,2,1,3]]
        original=[r.copy() for r in population]
        result=ga.mutate_population(population)
        self.assertEqual(result[0],original[0])
        self.assertEqual(population,original)
        route,history=ga.evolve()
        self.assertEqual(sorted(route),list(range(4)))
        self.assertAlmostEqual(ga.calculate_distance(route),min(history))

    def test_particle_quadratic(self):
        x,_=particle_search.pso_search(40,80,2.,2.,.6)
        self.assertLess(particle_search.f(x),.01)

    def test_course_searches(self):
        for func,args in [(sine_search.sca_algorithm,(20,30,-2,2,2)),(beetle_search.beetle_antennae_search_algorithm,(-2,2,2,30))]:
            x,y=func(*args)
            self.assertAlmostEqual(y,(1-x[0])**2+100*(x[1]-x[0]**2)**2)
            self.assertTrue(np.isfinite(y))

if __name__=='__main__': unittest.main()

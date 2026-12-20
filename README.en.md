<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<a href="README.ja.md">日本語</a>　·　<a href="README.md">English</a></p>

# Optimization Notes

How many ways can a traveling salesperson visit a set of cities? Where should a search move on a two-dimensional surface? These small experiments explore candidate representations, fitness evaluation, selection and position updates. They are intended for studying search behavior, rather than ranking algorithms.

## Following an experiment

The route experiment generates city coordinates and represents each route as a permutation. Each generation selects parents by route length, creates offspring through crossover and mutation, and retains elite routes. The numerical examples start within bounded search spaces and evaluate candidate positions with objective functions. A shared entry point fixes the random seed, writes JSON results and plots the route-distance history.

| File | Responsibility |
| --- | --- |
| `optimization/genetic_tsp.py` | Route encoding, distance, selection, crossover and mutation; elite routes are copied independently. |
| `optimization/particle_search.py` | Particle position and velocity updates on a quadratic objective. |
| `optimization/wolf_search.py` | Coordinate-wise updates guided by the current best position. |
| `optimization/sine_search.py` | Sine-based perturbations on the Rosenbrock function. |
| `optimization/beetle_search.py` | Bounded random displacements for numerical search. |
| `optimization/polar_search.py` | Population-mean updates and random perturbations on a sphere objective. |
| `optimization/demo.py` | Experiment setup, deterministic seeds, JSON output and plotting. |
| `tests/test_optimization.py` | Route validity, elite preservation and objective/result consistency. |

Use Python 3.12 in a virtual environment:

```sh
python -m pip install -r requirements.txt
python -m optimization.demo --seed 42
python -m unittest discover -s tests -v
```

Results are saved to `results/optimization/summary.json` and `convergence.png`. Set `--output` to change the destination.

These are simplified teaching implementations, not paper reproductions. Some omit mechanisms such as historical personal-best tracking or parameter schedules. Scores from different objectives are not directly comparable, and completing an iteration budget does not establish convergence to a global optimum.

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>

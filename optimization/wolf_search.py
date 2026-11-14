import math
import random

def rosenbrock_function(x):
    return (1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2

def grey_wolf_optimization(lower_bound, upper_bound, num_dimensions, num_wolves, max_iterations):
    wolves = [[random.uniform(lower_bound, upper_bound) for _ in range(num_dimensions)] for _ in range(num_wolves)]
    best_solution = wolves[0].copy()
    best_fitness = rosenbrock_function(wolves[0])
    for _ in range(max_iterations):
        for i in range(num_wolves):
            a = 2 - 2 * (_ / max_iterations)
            r1 = random.random()
            r2 = random.random()
            A = 2 * a * r1 - a
            C = 2 * r2
            D = [abs(C * best_solution[j] - wolves[i][j]) for j in range(num_dimensions)]
            new_position = [best_solution[j] - A * D[j] for j in range(num_dimensions)]
            new_position = [max(lower_bound, min(upper_bound, x)) for x in new_position]
            fitness = rosenbrock_function(new_position)
            if fitness < best_fitness:
                best_solution = new_position.copy()
                best_fitness = fitness
            wolves[i] = new_position
    return (best_solution, best_fitness)

import math
import random

def rosenbrock_function(x):
    return (1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2

def beetle_antennae_search_algorithm(lower_bound, upper_bound, num_dimensions, max_iterations):
    antenna_position = [random.uniform(lower_bound, upper_bound) for _ in range(num_dimensions)]
    best_solution = antenna_position.copy()
    best_fitness = rosenbrock_function(antenna_position)
    for _ in range(max_iterations):
        for i in range(num_dimensions):
            theta = random.uniform(0, 2 * math.pi)
            antenna_position[i] += random.uniform(lower_bound, upper_bound) * math.sin(theta)
            antenna_position[i] = max(lower_bound, min(upper_bound, antenna_position[i]))
        fitness = rosenbrock_function(antenna_position)
        if fitness < best_fitness:
            best_solution = antenna_position.copy()
            best_fitness = fitness
    return (best_solution, best_fitness)

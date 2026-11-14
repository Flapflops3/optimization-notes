import math
import random

def rosenbrock_function(x):
    return (1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2

def sca_algorithm(population_size, max_iterations, lower_bound, upper_bound, num_dimensions):
    population = []
    for _ in range(population_size):
        x = [random.uniform(lower_bound, upper_bound) for _ in range(num_dimensions)]
        population.append(x)
    best_solution = population[0]
    best_fitness = rosenbrock_function(best_solution)
    for iteration in range(max_iterations):
        for i in range(population_size):
            r1 = random.random()
            r2 = random.random()
            r3 = random.random()
            D = random.uniform(0, 1)
            if r3 >= 0.5:
                x = [population[i][j] + D * math.sin(r1) * abs(r2 * best_solution[j] - population[i][j]) for j in range(num_dimensions)]
            else:
                x = [population[i][j] - D * math.sin(r1) * abs(r2 * best_solution[j] - population[i][j]) for j in range(num_dimensions)]
            x = [max(lower_bound, min(upper_bound, x[j])) for j in range(num_dimensions)]
            A = 2 - iteration * (2 / max_iterations)
            fitness = rosenbrock_function(x)
            if fitness < best_fitness:
                best_solution = x
                best_fitness = fitness
            population[i] = x
    return (best_solution, best_fitness)
    return (best_solution, best_fitness)

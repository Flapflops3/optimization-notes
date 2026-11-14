import numpy as np
import random
import matplotlib.pyplot as plt

class TSPGeneticAlgorithm:

    def __init__(self, cities, population_size, elite_size, mutation_rate, generations):
        self.cities = cities
        self.population_size = population_size
        self.elite_size = elite_size
        self.mutation_rate = mutation_rate
        self.generations = generations

    def calculate_distance(self, route):
        total_distance = 0
        for i in range(len(route)):
            from_city = route[i]
            to_city = route[(i + 1) % len(route)]
            total_distance += np.linalg.norm(self.cities[from_city] - self.cities[to_city])
        return total_distance

    def create_route(self):
        route = list(range(len(self.cities)))
        random.shuffle(route)
        return route

    def create_initial_population(self):
        population = []
        for _ in range(self.population_size):
            population.append(self.create_route())
        return population

    def rank_routes(self, population):
        ranked_routes = sorted(population, key=lambda route: self.calculate_distance(route))
        return ranked_routes

    def selection(self, population):
        selected = population[:self.elite_size]
        fitness_sum = sum((1.0 / self.calculate_distance(route) for route in population))
        while len(selected) < len(population):
            rand = random.uniform(0, fitness_sum)
            partial_sum = 0
            for route in population:
                partial_sum += 1.0 / self.calculate_distance(route)
                if partial_sum >= rand:
                    selected.append(route)
                    break
        return selected

    def crossover(self, parent1, parent2):
        start = random.randint(0, len(parent1) - 1)
        end = random.randint(start + 1, len(parent1))
        child = [-1] * len(parent1)
        for i in range(start, end):
            child[i] = parent1[i]
        j = 0
        for i in range(len(parent2)):
            if parent2[i] not in child:
                while child[j] != -1:
                    j += 1
                child[j] = parent2[i]
        return child

    def crossover_population(self, population):
        children = []
        elite_size = len(population) - self.elite_size
        pool = random.sample(population, len(population))
        for i in range(self.elite_size):
            children.append(population[i].copy())
        for i in range(elite_size):
            child = self.crossover(pool[i], pool[len(population) - i - 1])
            children.append(child)
        return children

    def mutate(self, route):
        for i in range(len(route)):
            if random.uniform(0, 1) < self.mutation_rate:
                j = random.randint(0, len(route) - 1)
                route[i], route[j] = (route[j], route[i])
        return route

    def mutate_population(self, population):
        mutated_population = []
        for i, route in enumerate(population):
            mutated_route = route.copy() if i < self.elite_size else self.mutate(route.copy())
            mutated_population.append(mutated_route)
        return mutated_population

    def evolve(self):
        population = self.create_initial_population()
        best_distances = []
        best_route = None
        for _ in range(self.generations):
            ranked_population = self.rank_routes(population)
            best_distances.append(self.calculate_distance(ranked_population[0]))
            if best_route is None or self.calculate_distance(best_route) > best_distances[-1]:
                best_route = ranked_population[0].copy()
            selected_population = self.selection(ranked_population)
            children = self.crossover_population(selected_population)
            mutated_population = self.mutate_population(children)
            population = mutated_population
        return (best_route, best_distances)

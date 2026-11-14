import random
import random

def f(x):
    return x ** 2 - 4 * x + 4

def pso_search(num_particles, max_iter, c1, c2, w):
    particles = [(random.uniform(-10, 10), random.uniform(-10, 10)) for i in range(num_particles)]
    velocities = [(random.uniform(-1, 1), random.uniform(-1, 1)) for i in range(num_particles)]
    global_best = None
    global_best_fit = float('inf')
    for i in range(max_iter):
        for j in range(num_particles):
            x, y = particles[j]
            fit = f(x)
            if fit < global_best_fit:
                global_best = (x, y)
                global_best_fit = fit
        for j in range(num_particles):
            x, y = particles[j]
            vx, vy = velocities[j]
            pbest_x, pbest_y = particles[j]
            if f(pbest_x) > f(x):
                pbest_x = x
            new_vx = w * vx + c1 * random.random() * (pbest_x - x) + c2 * random.random() * (global_best[0] - x)
            new_vy = w * vy + c1 * random.random() * (pbest_y - y) + c2 * random.random() * (global_best[1] - y)
            new_x = x + new_vx
            new_y = y + new_vy
            particles[j] = (new_x, new_y)
            velocities[j] = (new_vx, new_vy)
    return global_best

import numpy as np

import config
from brain import genome_size


def create_population(rng, size):
    return [rng.uniform(-1, 1, genome_size()) for _ in range(size)]


def select(population, fitness, rng):
    picks = rng.integers(0, len(population), size=config.TOURNAMENT)
    best = picks[0]
    for i in picks:
        if fitness[i] > fitness[best]:  # was fitness[1]
            best = i
    return population[best]


def crossover(a, b, rng):
    mask = rng.random(len(a)) < 0.5
    child = np.where(mask, a, b)
    return child


def mutate(genome, rng):
    child = genome.copy()
    chosen = rng.random(len(genome)) < config.MUTATION_RATE
    noise = rng.normal(0, config.MUTATION_SCALE, len(genome))
    child[chosen] += noise[chosen]
    return child


def next_generation(population, fitness, rng):
    order = np.argsort(fitness)[::-1]  # best first

    new_population = []
    for i in order[:config.ELITE]:
        new_population.append(population[i].copy())

    while len(new_population) < len(population):
        a = select(population, fitness, rng)
        b = select(population, fitness, rng)
        child = mutate(crossover(a, b, rng), rng)
        new_population.append(child)

    return new_population
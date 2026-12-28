import numpy as np

import config
from ga import create_population, crossover, mutate, next_generation, select


def test_crossover_takes_genes_from_parents():
    a, b = np.zeros(100), np.ones(100)
    child = crossover(a, b, np.random.default_rng(0))
    assert set(child) == {0.0, 1.0}


def test_mutate_keeps_original():
    genome = np.zeros(200)
    child = mutate(genome, np.random.default_rng(0))
    assert np.all(genome == 0)
    assert np.any(child != 0)


def test_select_prefers_fitter():
    rng = np.random.default_rng(0)
    population = create_population(rng, 10)
    fitness = list(range(10))
    wins = [select(population, fitness, rng) for _ in range(200)]
    average_index = np.mean([next(i for i, g in enumerate(population) if np.array_equal(g, w)) for w in wins])
    assert average_index > 6


def test_next_generation_keeps_best():
    rng = np.random.default_rng(0)
    population = create_population(rng, config.POPULATION)
    fitness = list(range(config.POPULATION))
    new = next_generation(population, fitness, rng)
    assert len(new) == config.POPULATION
    assert np.array_equal(new[0], population[-1])
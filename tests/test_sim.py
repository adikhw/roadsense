import numpy as np

import config
from brain import genome_size
from ga import create_population
from sim import Agent, run_generation
from track import load_track


def test_idle_car_dies_from_stall():
    track = load_track("maps/map1.png")
    agent = Agent(np.zeros(genome_size()), track)
    for _ in range(config.STALL_LIMIT + 1):
        agent.step()
    assert not agent.alive


def test_reaching_checkpoint_counts():
    track = load_track("maps/map1.png")
    agent = Agent(np.zeros(genome_size()), track)
    agent.car.x, agent.car.y = track.checkpoints[0]
    agent.step()
    assert agent.passed == 1
    assert agent.fitness() >= 1000


def test_one_fitness_per_genome():
    track = load_track("maps/map1.png")
    population = create_population(np.random.default_rng(0), 5)
    assert len(run_generation(population, track)) == 5
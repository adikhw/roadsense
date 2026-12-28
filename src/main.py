import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pygame

import config
import render
from car import Car
from ga import create_population, next_generation
from sensor import read_sensors
from sim import Agent, run_generation
from track import load_track


def drive():
    pygame.init()
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    clock = pygame.time.Clock()
    track = load_track("maps/map1.png")
    car = Car(*track.start, track.angle)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        steer = keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
        throttle = keys[pygame.K_UP] - keys[pygame.K_DOWN]
        car.update(steer, throttle)

        if car.collides(track):
            car = Car(*track.start, track.angle)

        readings = read_sensors(track, car)

        render.draw_track(screen, track)
        render.draw_car(screen, car)
        render.draw_sensors(screen, car, readings)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


def train():
    pygame.init()
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    clock = pygame.time.Clock()

    tracks = [load_track(f"maps/map{i}.png") for i in (1, 2, 3)]
    rng = np.random.default_rng()
    population = create_population(rng, config.POPULATION)
    current_track = tracks[0]

    def on_frame(agents):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        render.draw_track(screen, current_track)
        for agent in agents:
            if agent.alive:
                render.draw_car(screen, agent.car)
        pygame.display.flip()
        clock.tick(60)

    generation = 0
    history = []
    while True:
        generation += 1
        scores_per_map = []
        for track in tracks:
            current_track = track
            scores_per_map.append(run_generation(population, track, on_frame))

        fitness = np.mean(scores_per_map, axis=0)
        best_index = np.argmax(fitness)
        np.save("models/best.npy", population[best_index])
        print(generation, max(fitness), np.mean(fitness))
        history.append((max(fitness), np.mean(fitness)))
        np.save("models/history.npy", np.array(history))
        population = next_generation(population, fitness, rng)


def run_test(map_path):
    if not Path("models/best.npy").exists():
        print("Train first")
        return
    if not Path(map_path).exists():
        print("Map not found")
        return

    pygame.init()
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    clock = pygame.time.Clock()

    genome = np.load("models/best.npy")
    track = load_track(map_path)
    agent = Agent(genome, track)
    lap = len(track.checkpoints)
    steps = 0

    while agent.alive and agent.passed < lap and steps < config.MAX_STEPS:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        agent.step()
        steps += 1

        render.draw_track(screen, track)
        render.draw_car(screen, agent.car)
        pygame.display.flip()
        clock.tick(60)

    print(agent.passed, "/", lap)
    pygame.quit()


def plot():
    if not Path("models/history.npy").exists():
        print("Train first")
        return
    history = np.load("models/history.npy")
    plt.plot(history[:, 0], label="best")
    plt.plot(history[:, 1], label="average")
    plt.xlabel("generation")
    plt.ylabel("fitness")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "drive"
    if mode == "train":
        train()
    elif mode == "test":
        map_path = sys.argv[2] if len(sys.argv) > 2 else "maps/map4.png"
        run_test(map_path)
    elif mode == "plot":
        plot()
    else:
        drive()
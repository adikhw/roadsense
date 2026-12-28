import sys

import numpy as np
import pygame

import config
import render
from car import Car
from ga import create_population, next_generation
from sensor import read_sensors
from sim import run_generation
from track import load_track


def drive():
  pygame.init()
  screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
  clock = pygame.time.Clock()
  path = "maps/map1.png"
  track = load_track(path)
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
  track = load_track("maps/map1.png")
  rng = np.random.default_rng()
  population = create_population(rng, config.POPULATION)

  def on_frame(agents):
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()

    render.draw_track(screen, track)
    for agent in agents:
      if agent.alive:
        render.draw_car(screen, agent.car)
    pygame.display.flip()
    clock.tick(60)

  generation = 0
  while True:
    generation += 1
    fitness = run_generation(population, track, on_frame)
    print(generation, max(fitness), np.mean(fitness))
    population = next_generation(population, fitness, rng)


if __name__ == "__main__":
  mode = sys.argv[1] if len(sys.argv) > 1 else "drive"
  if mode == "train":
    train()
  else:
    drive()

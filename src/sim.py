import math 

import config
from brain import think
from car import Car
from sensor import read_sensors


class Agent:
    def __init__(self, genome, track):
        self.genome =genome
        self.track = track
        self.car = Car(*track.start, track.angle)
        self.alive = True
        self.passed = 0
        self.idle = 0

    def next_target(self):
        index = self.passed % len(self.track.checkpoints)
        return self.track.checkpoints[index]

    def distance_to_target(self):
        return math.dist((self.car.x, self.car.y), self.next_target())

    def step(self):
        if not self.alive:
            return

        inputs = read_sensors(self.track, self.car)
        inputs.append(self.car.speed / config.MAX_SPEED)
        steer, throttle = think(self.genome, inputs)
        self.car.update(steer, throttle)
        self.idle += 1

        if self.distance_to_target() < config.CHECKPOINT_RADIUS:
            self.passed += 1
            self.idle = 0

        if self.car.collides(self.track) or self.idle > config.STALL_LIMIT:
            self.alive = False

    def fitness(self):
        closeness = 500 * (1 - min(self.distance_to_target() / 1000, 1))
        return self.passed * 1000 + closeness


def run_generation(genomes, track, on_frame=None):
  agents = [Agent(genome, track) for genome in genomes]
  for step in range(config.MAX_STEPS):
    for agent in agents:
      agent.step()
    if on_frame is not None:
      on_frame(agents)
    if all(not agent.alive for agent in agents):
      break
  return [agent.fitness() for agent in agents]

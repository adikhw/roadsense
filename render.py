"""Ready-made drawing code for RoadSense. No need to edit."""
import math

import pygame

import config

_cache = {}


def _load(path):
    if path not in _cache:
        _cache[path] = pygame.image.load(path).convert_alpha()
    return _cache[path]


def draw_track(screen, track, show_checkpoints=False):
    screen.blit(track.image, (0, 0))
    if show_checkpoints:
        for point in track.checkpoints:
            pygame.draw.circle(screen, (255, 255, 255), point, 4)


def draw_car(screen, car):
    image = pygame.transform.rotate(_load("assets/car.png"), -math.degrees(car.angle))
    screen.blit(image, image.get_rect(center=(car.x, car.y)))


def draw_sensors(screen, car, readings):
    for degrees, value in zip(config.SENSOR_ANGLES, readings):
        angle = car.angle + math.radians(degrees)
        length = value * config.SENSOR_RANGE
        end = (car.x + math.cos(angle) * length, car.y + math.sin(angle) * length)
        pygame.draw.line(screen, (255, 230, 0), (car.x, car.y), end, 1)
        pygame.draw.circle(screen, (255, 80, 0), end, 3)

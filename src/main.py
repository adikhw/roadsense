import pygame

import sys

import config
import render
from car import Car
from sensor import read_sensors
from track import load_track


def drive():
    pygame.init()
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    clock = pygame.time.Clock()
    path = sys.argv[1] if len(sys.argv) > 1 else "maps/map1.png"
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


if __name__ == "__main__":
    drive()
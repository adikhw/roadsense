import math

import config


class Car:
    def __init__(self, x, y, angle=0):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = 0

    def update(self, steer, throttle):
        self.speed += throttle * config.ACCEL
        self.speed = max(self.speed, 0)
        self.speed = min(self.speed, config.MAX_SPEED)
        self.angle += steer * config.TURN_RATE
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed

    def collides(self, track):
        r = config.CAR_RADIUS
        points = [
            (self.x - r, self.y),  # left
            (self.x + r, self.y),  # right
            (self.x, self.y - r),  # top
            (self.x, self.y + r),  # bottom
        ]
        for x, y in points:
            if track.is_wall(x, y):
                return True
        return False
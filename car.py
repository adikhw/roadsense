import math
import config

class Car:
    def __init__(self, x, y, angle = 0):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = 0

    def update(self,steer, throttle):
        self.speed += throttle * config.ACCEL
        self.speed = max(self.speed, 0)
        self.speed = min(self.speed, config.MAX_SPEED)
        self.angle += steer * config.TURN_RATE
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed
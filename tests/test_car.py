import math

import config
from car import Car


def test_moves_right_when_angle_zero():
    car = Car(100, 100)
    car.update(0, 1)
    assert car.x > 100
    assert math.isclose(car.y, 100)


def test_speed_is_clamped():
    car = Car(0, 0)
    for _ in range(100):
        car.update(0, 1)
    assert car.speed == config.MAX_SPEED
    for _ in range(100):
        car.update(0, -1)
    assert car.speed == 0


def test_positive_steer_turns_down_on_screen():
    car = Car(0, 0)
    for _ in range(5):
        car.update(1, 1)
    assert car.y > 0
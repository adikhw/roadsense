import numpy as np

import config
from car import Car
from sensor import cast_ray, read_sensors
from track import Track


def make_corridor():
    road = np.zeros((config.WIDTH, config.HEIGHT), dtype=bool)
    road[40:400, 40:80] = True
    return Track(road, (60, 60), [])


def test_side_is_closer_than_front():
    readings = read_sensors(make_corridor(), Car(60, 60))
    assert len(readings) == len(config.SENSOR_ANGLES)
    assert readings[2] > readings[0]
    assert readings[2] > readings[4]


def test_values_between_zero_and_one():
    value = cast_ray(make_corridor(), 60, 60, 0)
    assert 0 < value <= 1
import math

import config


def cast_ray(track, x, y, angle):
    distance = 0
    while distance < config.SENSOR_RANGE:
        distance += config.SENSOR_STEP
        point_x = x + math.cos(angle) * distance
        point_y = y + math.sin(angle) * distance
        if track.is_wall(point_x, point_y):
            break
    return min(distance, config.SENSOR_RANGE) / config.SENSOR_RANGE


def read_sensors(track, car):
    return [
        cast_ray(track, car.x, car.y, car.angle + math.radians(offset))
        for offset in config.SENSOR_ANGLES
    ]
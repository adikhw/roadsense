import json

import pygame

import config


class Track:
    def __init__(self, road, start, checkpoints, angle = 0, image = None):
        self.road = road
        self.start = start
        self.checkpoints = checkpoints
        self.angle = angle
        self.image = image

    def is_wall(self, x, y):
        if x < 0 or x >= config.WIDTH or y < 0 or y >= config.HEIGHT:
            return True
        return not self.road[int(x)][int(y)]

def load_track(path):
    mask = pygame.image.load(path.replace(".png", "_mask.png"))
    pixels = pygame.surfarray.array3d(mask)
    road = pixels[:, :, 0] > 127

    with open(path.replace(".png", ".json")) as file:
        data = json.load(file)

    image = pygame.image.load(path)
    return Track(road, data["start"], data["checkpoints"], data["angle"], image)

        
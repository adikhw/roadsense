import numpy as np

import config
from car import Car
from track import Track, load_track


def make_box():
    road = np.zeros((config.WIDTH, config.HEIGHT), dtype=bool)
    road[100:300, 100:200] = True
    return Track(road, (150, 150), [(250, 150)])


def test_walls_and_outside():
    track = make_box()
    assert track.is_wall(0, 0)
    assert not track.is_wall(150, 150)
    assert track.is_wall(-10, 50)
    assert track.is_wall(9999, 50)


def test_car_collision():
    track = make_box()
    assert not Car(150, 150).collides(track)
    assert Car(102, 150).collides(track)


def test_all_maps_load():
    for number in range(1, 5):
        track = load_track(f"maps/map{number}.png")
        assert not Car(*track.start, track.angle).collides(track)
        assert not any(track.is_wall(*point) for point in track.checkpoints)
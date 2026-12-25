import config


def test_config_is_sane():
    assert config.ELITE < config.POPULATION
    assert config.N_INPUT == len(config.SENSOR_ANGLES) + 1
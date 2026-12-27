import numpy as np

import config
from brain import genome_size, think


def test_genome_size():
    assert genome_size() == 56


def test_zero_genome_gives_zero_output():
    output = think(np.zeros(genome_size()), np.ones(config.N_INPUT))
    assert np.allclose(output, [0, 0])


def test_output_in_range():
    rng = np.random.default_rng(1)
    output = think(rng.uniform(-5, 5, genome_size()), np.ones(config.N_INPUT))
    assert output.shape == (config.N_OUTPUT,)
    assert np.all(np.abs(output) <= 1)


def test_last_value_is_output_bias():
    genome = np.zeros(genome_size())
    genome[-1] = 1.0
    output = think(genome, np.zeros(config.N_INPUT))
    assert np.allclose(output, [0, np.tanh(1.0)])
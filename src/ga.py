import numpy as np

import config
from brain import genome_size


def create_population(rng, size):
  return [rng.uniform(-1, 1, genome_size()) for _ in range(size)]


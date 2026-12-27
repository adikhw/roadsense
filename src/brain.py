import numpy as np

import config


def genome_size() -> int:
    input_size = config.N_INPUT
    hidden_size = config.N_HIDDEN
    output_size = config.N_OUTPUT
    
    w1 = input_size * hidden_size   # 36
    b1 = hidden_size                # 6
    w2 = hidden_size * output_size  # 12
    b2 = output_size                # 2
    
    return w1 + b1 + w2 + b2        # 56


def think(genome: np.ndarray, inputs: np.ndarray) -> np.ndarray:
    input_size = config.N_INPUT
    hidden_size = config.N_HIDDEN
    output_size = config.N_OUTPUT

    end_w1 = input_size * hidden_size
    end_b1 = end_w1 + hidden_size
    end_w2 = end_b1 + (hidden_size * output_size)

    W1 = genome[:end_w1].reshape((hidden_size, input_size))
    b1 = genome[end_w1:end_b1]
    W2 = genome[end_b1:end_w2].reshape((output_size, hidden_size))
    b2 = genome[end_w2:]

    hidden = np.tanh(W1 @ inputs + b1)
    output = np.tanh(W2 @ hidden + b2)

    return output

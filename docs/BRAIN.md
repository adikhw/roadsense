# Otak

Neural network kecil dengan susunan `[6, 6, 2]` dan aktivasi tanh.

- **Input:** 5 sensor dan kecepatan (dibagi `MAX_SPEED`)
- **Hidden:** 6 neuron
- **Output:** setir dan gas, masing-masing -1 sampai 1

## Genome

Semua bobot dan bias dijejer menjadi satu array berisi 56 angka.

| Bagian | Jumlah | Index |
|---|---|---|
| W1 | 36 | 0 sampai 35 |
| b1 | 6 | 36 sampai 41 |
| W2 | 12 | 42 sampai 53 |
| b2 | 2 | 54 sampai 55 |

Bentuk satu array ini memudahkan crossover dan mutasi.

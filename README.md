# RoadSense

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)

Project belajar membuat mobil 2D yang belajar menyetir sendiri. Fisika mobil, tabrakan, sensor, neural network, dan genetic algorithm ditulis sendiri, tanpa PyTorch, TensorFlow, atau library genetic algorithm. Dilatih 40 generasi di 3 map, model terbaiknya mencapai **7 dari 17 checkpoint** di map ke-4 yang belum pernah dilihat.

Semuanya berjalan lokal.

![Training di map2](docs/TRAINING_map2.png)

## Isi project

- [Mobil dan map](#mobil-dan-map)
- [Sensor](#sensor)
- [Otak](#otak)
- [Evolusi](#evolusi)
- [Training dan hasil](#training-dan-hasil)

## Menjalankan

Project ini memakai [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run src/main.py
```

| Perintah | Fungsi |
|---|---|
| `uv run src/main.py` | Menyetir manual di map1 dengan tombol panah |
| `uv run src/main.py train` | Melatih 100 generasi tanpa jendela, progres tampil di terminal |
| `uv run src/main.py test` | Mencoba model terbaik di map4 |
| `uv run src/main.py test maps/map1.png` | Mencoba model terbaik di map lain |
| `uv run src/main.py plot` | Menampilkan grafik fitness |

`train` selalu mulai dari awal dan menimpa `models/best.npy`.

Model tidak disertakan di repo, jadi jalankan `train` dulu sebelum `test`.

Menjalankan tes:

```bash
uv run pytest
```

## Mobil dan map

Mobil punya posisi, arah, dan kecepatan. Kalau salah satu titik badannya keluar jalan, mobil dianggap nabrak.

Penjelasan lengkap: [Mobil dan map](docs/CAR_AND_TRACK.md)

## Sensor

5 sensor mengukur jarak ke tembok di sekitar bagian depan mobil.

Penjelasan lengkap: [Sensor](docs/SENSOR.md)

## Otak

Neural network `[6, 6, 2]`: menerima 5 sensor dan kecepatan, mengeluarkan setir dan gas.

Penjelasan lengkap: [Otak](docs/BRAIN.md)

## Evolusi

Tidak ada backpropagation. Otak yang nyetirnya paling jauh dipilih, disilangkan, lalu dimutasi.

Penjelasan lengkap: [Genetic algorithm](docs/GENETIC.md)

## Training dan hasil

![Grafik fitness](docs/FITNESS.png)

| Uji | Hasil |
|---|---|
| Generasi | 40 |
| Map latihan | map1, map2, map3 |
| Checkpoint di map4 | 7 / 17 |

Penjelasan lengkap: [Training dan hasil](docs/TRAINING.md)

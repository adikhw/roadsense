
# RoadSense

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)

RoadSense adalah project simulasi AI Agent dalam lingkungan mengemudi 2D. Agent dirancang untuk belajar mengemudi secara mandiri dengan memanfaatkan sensor, neural network sederhana, dan genetic algorithm sebagai metode evolusinya.

Project ini berfokus pada pembangunan AI dari nol, mulai dari sistem sensor dan pengambilan keputusan hingga proses evolusi untuk meningkatkan kemampuan mengemudi Agent. Tujuan akhirnya adalah menghasilkan Agent yang mampu menghindari rintangan dan menavigasi map yang belum pernah ditemui selama training.

## Status project

**Work in Progress**

## Cara menjalankan

```bash
uv sync
uv run src/main.py                  # map1
uv run src/main.py maps/map3.png    # map lain
```

Panah atas/bawah untuk gas dan rem, kiri/kanan untuk belok.

## Tujuan project

Membangun AI Agent yang mampu mempelajari navigasi dan mengemudi secara mandiri melalui genetic algorithm, kemudian menguji kemampuannya dalam menghadapi lingkungan baru yang belum pernah digunakan selama proses training.

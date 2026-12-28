# Genetic algorithm

Satu populasi berisi 60 mobil, awalnya dengan genome acak antara -1 dan 1.

## Fitness

`checkpoint yang dilewati × 1000 + kedekatan ke checkpoint berikutnya` (kedekatan maksimal 500).

Checkpoint harus dilewati berurutan, jadi mobil yang berputar di tempat tidak diuntungkan. Mobil mati kalau nabrak atau 300 frame tanpa checkpoint baru.

## Generasi berikutnya

1. **Elitisme:** 4 genome terbaik disalin tanpa diubah.
2. **Tournament selection:** ambil 5 genome acak, yang fitness-nya tertinggi jadi orang tua.
3. **Crossover:** tiap gen anak diambil acak dari salah satu orang tua.
4. **Mutasi:** tiap gen punya peluang 10% ditambah angka acak (skala 0.5).

Langkah 2 sampai 4 diulang sampai populasi kembali 60.

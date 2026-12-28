# Training dan hasil

Tiap genome dicoba di map1, map2, dan map3, lalu fitness-nya dirata-rata. Satu percobaan paling lama 1500 frame.

## Map latihan

### map1
![map1](TRAINING_map1.png)

### map2
![map2](TRAINING_map2.png)

### map3
![map3](TRAINING_map3.png)

## Grafik fitness

![Grafik fitness](FITNESS.png)

Selama 40 generasi:

- **Best** naik cepat di sekitar 10 generasi pertama, lalu pelan sampai sekitar 44.000. Garisnya tidak pernah turun karena elite disalin utuh dan map latihannya tetap.
- **Average** naik sampai sekitar 39.000 di generasi 20-an, lalu turun naik di kisaran 31.000 sampai 37.000.

## Tes di map4

Model terbaik mencapai **7 dari 17 checkpoint**, lalu nabrak. Titik nabraknya selalu sama karena tes tidak memakai angka acak.

Artinya mobil sudah lancar di map latihan, tetapi belum bisa menggeneralisasi ke bentuk jalan yang baru.

## Yang bisa dicoba

- Training ulang beberapa kali dan membandingkan hasilnya.
- Menambah map latihan (tanpa memasukkan map4).
- Mencerminkan map sebagai latihan tambahan.

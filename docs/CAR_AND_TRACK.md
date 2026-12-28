# Mobil dan map

## Gerak mobil

Mobil menyimpan `x`, `y`, `angle` (radian), dan `speed`. Tiap frame:

1. Gas mengubah kecepatan, dibatasi antara 0 dan `MAX_SPEED`.
2. Setir mengubah arah.
3. Posisi bergeser sebesar `cos(angle) * speed` dan `sin(angle) * speed`.

Di layar, y bertambah ke bawah, jadi `angle` yang membesar berarti belok kanan.

## Map

Tiap map terdiri dari tiga file: gambar untuk ditampilkan, mask untuk menentukan mana yang jalan, dan JSON berisi posisi start, arah awal, serta checkpoint.

## Tabrakan

Empat titik di sekeliling pusat mobil dicek. Kalau salah satunya di luar jalan atau di luar layar, mobil nabrak.

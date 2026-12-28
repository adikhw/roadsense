# Sensor

Mobil punya 5 sensor di sudut -90°, -45°, 0°, 45°, dan 90° dari arah hadapnya.

## Raycast

Sebuah titik maju 5 px demi 5 px dari mobil sampai kena tembok atau mencapai jarak maksimum 200 px. Jaraknya lalu dibagi 200.

| Bacaan | Arti |
|---|---|
| mendekati 0 | tembok sangat dekat |
| 0.4 | tembok berjarak 80 px |
| 1.0 | tidak ada tembok dalam jangkauan |

Mobil tidak tahu posisinya di map. Yang dia tahu hanya jarak ke tembok dan kecepatannya, supaya tidak sekadar menghafal koordinat.

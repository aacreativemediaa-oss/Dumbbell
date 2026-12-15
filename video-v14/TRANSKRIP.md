# Transkrip & Log Suntingan v14: Infografik Squat + Front Raise (Otot Realistik pada Badan)

Brief: hanya infografik latihan sahaja.
1. Otot yang dilatih: guna visual otot realistik pada orang dalam video.
2. Tips: mulakan tanpa beban dahulu, kemudian naik ke 1kg dan 2kg.

Ikut format terkini (`docs/Format-Terkini-Dis-2026.pdf`), dengan semakan v9: tulisan −10% dan kiraan reps kecil.

## 1. Video sumber

`IMG_1163.MOV` (Drive `1jL4VSCa…`, fail yang sama seperti v10). Tempoh 19.97s, iPhone 4K HDR (HLG, BT.2020, 10-bit), 59.94fps.

- Ditukar ke SDR BT.709 (tone-map hable), saiz 1080×1920, 60fps, CRF 12.
- Potongan, susunan dan kelajuan dikekalkan.

## 2. Transkrip

Whisper `large-v3` (Bahasa Melayu, VAD): **tiada percakapan**.

Audio asal dikekalkan tanpa diubah: salinan bit demi bit, −53.5 LUFS. Tiada muzik dan tiada SFX.

## 3. Otot realistik pada badan model

Fail: `assets/media/main-otot.mp4`. Pada 1.0–10.55s, otot sebenar "dilukis" pada badan model dan bergerak bersama setiap squat.

Cara ia dibuat:
- **Penjejakan badan:** MediaPipe PoseLandmarker (model heavy, mod video) memberi 33 titik badan dan topeng badan untuk setiap frame (1198/1198 frame dikesan). Titik dilicinkan dengan purata 7 frame.
- **Tekstur otot:** gambar anatomi realistik domain awam, *Muscles anterior* (Wikimedia Commons, Mikael Häggström, berdasarkan Gray's Anatomy). Butiran sumber ada dalam `assets/img/SUMBER.md`.
- **Cara letak:** setiap otot di-warp mengikut paksi badan. Ia dipotong mengikut topeng badan dan tidak menutup lengan atau dumbbell.

| Otot | Paksi | Mula |
|---|---|---|
| Peha depan (quadriceps) | pinggul → lutut | 1.0s |
| Core (abdomen) | dada → pinggul | 2.6s |
| Bahu depan (deltoid) | bahu → lengan atas | 4.2s |

Semua otot pudar keluar pada 10.25–10.55s.

Punggung (glutes) dan peha belakang (hamstrings) menghadap ke belakang dan tidak kelihatan dari kamera depan. Jadi dua otot ini disenaraikan sebagai pill sahaja.

## 4. Infografik

| Masa | Infografik |
|---|---|
| 0.25–10.45s | Panel kecil kanan atas (x 655–981, y 300–), di luar kawasan kepala dan dumbbell. Chip **OTOT YANG DILATIH**, kemudian pill pink yang masuk serentak dengan otot pada badan: **Peha depan** 1.0s · **Core** 2.6s · **Bahu depan** 4.2s · **Punggung** 5.8s · **Peha belakang** 7.0s |
| 10.65–19.75s | Chip **TIPS PEMULA**, tajuk "Mulakan **tanpa beban** dulu, kemudian naik". Langkah: **TANPA BEBAN** ("Mula sini") → **1KG** ("Langkah 2") → **2KG** ("Langkah 3") |
| 1.7–19.97s | Kotak kecil **REPS** di atas kanan panel, nombor naik 1 → 12 |

Panel tips (sama kedudukan seperti v10):
- y 1006–1350;
- hitam 50%, border putih 5px, radius 30px, lebar 882px pada x = 99.

Saiz tulisan: tajuk/pill 23.4px · label 27px · chip 13.5px · nombor reps 41px.

**Kiraan reps** (sama seperti v10, daripada ketinggian baju merah):

| Rep | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Saat | 1.87 | 3.40 | 4.97 | 6.60 | 8.17 | 9.80 | 11.37 | 12.97 | 14.53 | 16.10 | 17.70 | 19.30 |

## 5. Fail akhir

(akan dikemas kini selepas render)

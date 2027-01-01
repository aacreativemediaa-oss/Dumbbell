# Transkrip & Log Suntingan v17: Hook Raya Mac 2027 + Infografik Deadlift

Brief: tambah headline hook dan infografik/pill sahaja.
- **Hook:** "Raya Mac 2027, korang dah start trim gelebeh sekarang"
- **Infografik:**
  1. Otot yang dilatih untuk deadlift
  2. Step by step
  3. Tips: mulakan dengan partial squat dan level up kepada deep squat

Ikut format terkini (`docs/Format-Terkini-Dis-2026.pdf`, jenis *hook + infografik + pills*), dengan semakan klien
sejak v9: tulisan −10% dan kiraan reps kecil. Susun atur sama seperti v15/v16 yang telah diluluskan:
- hook di atas, satu saiz, putih + kuning, kekal sampai habis video;
- panel di tengah;
- semua elemen dalam zon selamat TikTok;
- panel otot guna gambar anatomi realistik.

## 1. Video sumber

`New Task` (Drive `12HaVH9X…`): 20.95s, 1080×1920, 60fps, SDR BT.709 (HEVC), audio AAC stereo −48.2 LUFS.

- Disediakan sebagai H.264 CRF 12. Audio disalin terus (MD5 sama).
- Satu shot sahaja: bilik, baju hitam, dumbbell deadlift.
- Potongan, susunan dan kelajuan dikekalkan.

## 2. Transkrip

Whisper `large-v3` (Bahasa Melayu, VAD): **tiada percakapan**. Audio asal dikekalkan tanpa diubah. Tiada muzik dan tiada SFX.

## 3. Kedudukan

Kedudukan kepala dijejak dengan MediaPipe Pose setiap frame. Kepala bergerak dari y ≈ 164 (berdiri) hingga dagu
y ≈ 1103 (bawah deep squat), pada x 331–521.

| Jalur y (zon TikTok) | Julat x yang selamat |
|---|---|
| 240–840 | 120–960 |
| 840–1260 | 120–780 |

Kedudukan setiap elemen:
- **Hook:** y 252–380, x 120–960, Anton 56px, dari 0.2s hingga habis video. Hook menutup muka ketika model berdiri; klien sudah terima perkara ini pada v15/v16.
- **Panel:** y 846–1226, x 120–780, di tengah skrin. Pada titik paling bawah setiap rep, muka model berada di belakang panel.
- **Kiraan reps:** y 772–838, dengan tepi kanan pada x 780.

## 4. Grafik

| Masa | Grafik |
|---|---|
| 0.2–20.95s | **Hook**, 2 baris dengan satu saiz (Anton 56px, outline hitam, Slam), dua warna putih + kuning: "**RAYA MAC 2027,** KORANG DAH" / "START **TRIM GELEBEH** SEKARANG" |
| 2.9–7.0s | Chip **OTOT YANG DILATIH**: gambar anatomi realistik depan dan belakang. Pill pink masuk satu demi satu dan menyalakan otot: Punggung · Peha belakang · Belakang bawah · Peha depan · Core |
| 7.2–12.55s | Chip **STEP BY STEP** (lihat jadual di bawah) |
| 12.75–20.75s | Chip **TIPS PEMULA**: "Mulakan dengan **partial squat**, kemudian level up ke deep squat". Dua ikon: PARTIAL SQUAT (Mula sini) → DEEP SQUAT (Level up) |
| 0.93–20.95s | Kotak kecil **REPS**, nombor naik 1 → 12 |

Rakaman sendiri menunjukkan tips ini: rep 1–5 separa (partial), dan rep 6–12 dalam (deep). Ikon DEEP SQUAT masuk pada
rep dalam (14.95s) dan berdenyut pada setiap rep dalam selepas itu.

Langkah step by step, setiap satu masuk pada fasa gerakan yang sama dalam rakaman. Langkah yang sudah lepas jadi malap 45%.
Pada rep kedua dan ketiga, sorotan mengikut gerakan sekali lagi.

| # | Langkah | Fasa gerakan |
|---|---|---|
| 1 | Berdiri, dumbbell **di sisi badan** | Berdiri |
| 2 | Tolak punggung ke belakang, **belakang lurus** | Turun |
| 3 | Tolak lantai, naik berdiri, **kepit punggung** | Naik |

Saiz tulisan selepas −10%: hook 56px, pill/tajuk 23.4px, label 27px, chip 13.5px, nombor reps 41px.

**Kiraan reps**: titik paling rendah kepala setiap rep, daripada MediaPipe Pose.

| Rep | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Saat | 0.93 | 2.85 | 4.73 | 6.58 | 8.35 | 9.95 | 11.57 | 13.17 | 14.95 | 16.70 | 18.42 | 20.20 |

## 5. Fail akhir

`renders/Hook-Raya-Mac-2027-Deadlift-FINAL-CRF14.mp4` (di-render selepas klien beri "Ok render"):
- video H.264 CRF 14, 1080×1920, 60fps, SDR BT.709;
- 20.95s, kira-kira 15 Mbps, 40 MB;
- audio AAC disalin terus daripada sumber (MD5 audio sama, −48.2 LUFS).

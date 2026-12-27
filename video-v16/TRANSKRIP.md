# Transkrip & Log Suntingan v16: Hook Raya + Infografik Squat + Front Raise

Brief: tambah headline hook dan infografik/pill sahaja.
- **Hook:** "Tahan sikit lagi! Raya ni pakai Elrah atau ESR?"
- **Infografik:**
  1. Otot yang dilatih (squat + front raise)
  2. Step by step
  3. Tips: mulakan tanpa beban dahulu, kemudian 1kg dan 2kg

Ikut format terkini (`docs/Format-Terkini-Dis-2026.pdf`, jenis *hook + infografik + pills*), dengan semakan klien
sejak v9: tulisan −10% dan kiraan reps kecil. Susun atur seperti v15 yang telah diluluskan: hook di atas dengan satu saiz,
putih + kuning; panel di tengah; semua elemen dalam zon selamat TikTok. Panel otot guna gambar anatomi realistik.

## 1. Video sumber

`New Task` (Drive `1u70FdMo…`): 17.58s, 1080×1920, 60fps, SDR BT.709 (HEVC), audio AAC stereo −42.5 LUFS.

- Disediakan sebagai H.264 CRF 12. Audio disalin terus (MD5 sama).
- Dua shot:
  - bilik, baju hitam: 0–9.767s (sama dengan shot pertama v15);
  - padang, baju jersi: 9.767–17.58s.
- Potongan, susunan dan kelajuan dikekalkan.

## 2. Transkrip

Whisper `large-v3` (Bahasa Melayu, VAD): **tiada percakapan**. Audio asal dikekalkan tanpa diubah. Tiada muzik dan tiada SFX.

## 3. Kedudukan

Kedudukan kepala dijejak dengan MediaPipe Pose setiap frame. Kepala bergerak dari y ≈ 113 (berdiri, shot padang) hingga dagu y ≈ 1067
(bawah squat), pada x 394–625.

Susun atur ikut semakan klien pada v15:
1. Hook di atas, tulisan lain di tengah.
2. Semua elemen dalam **zon selamat TikTok**. Zon ini mengikut nisbah 720×1280 TikTok, diskala ke 1080×1920:

| Jalur y | Julat x yang selamat |
|---|---|
| 240–840 | 120–960 |
| 840–1260 | 120–780 |

Kedudukan setiap elemen:
- **Hook:** y 252–380, x 120–960, Anton 56px, kekal dari 0.2s hingga habis video. Setiap kali model berdiri, hook menutup muka, kerana TikTok tidak membenarkan teks di atas y 240. Klien memilih untuk mengekalkan kedudukan ini.
- **Panel:** y 846–1226, x 120–780 (lebar 660px), di tengah skrin. Pada titik paling bawah setiap squat (≈0.3s), muka model berada di belakang panel.
- **Kiraan reps:** y 772–838, dengan tepi kanan pada x 780.

## 4. Grafik

| Masa | Grafik |
|---|---|
| 0.2–17.58s | **Hook** (klien: kekal sampai habis video), 2 baris dengan satu saiz (Anton 56px, outline hitam, Slam), dua warna putih + kuning: "TAHAN SIKIT LAGI!" / "RAYA NI PAKAI **ELRAH** ATAU **ESR?**" |
| 2.9–6.0s | Chip **OTOT YANG DILATIH**: gambar anatomi realistik depan dan belakang. Pill pink masuk satu demi satu dan menyalakan otot: Peha depan · Punggung · Peha belakang · Bahu depan · Core |
| 6.2–9.75s | Chip **STEP BY STEP** (lihat jadual di bawah) |
| 9.95–17.4s | Chip **TIPS PEMULA**: "Mulakan **tanpa beban** dulu, kemudian naik". Langkah: TANPA BEBAN (Mula sini) → 1KG (Langkah 2) → 2KG (Langkah 3) |
| 1.03–17.6s | Kotak kecil **REPS**, nombor naik 1 → 11 |

Langkah step by step, setiap satu masuk pada fasa gerakan yang sama dalam rakaman. Langkah yang sudah lepas jadi malap 45%.
Pada rep kedua, sorotan mengikut gerakan sekali lagi.

| # | Langkah | Fasa gerakan |
|---|---|---|
| 1 | Berdiri, kaki **selebar bahu** | Berdiri |
| 2 | Squat + angkat dumbbell **paras bahu** | Turun |
| 3 | Naik berdiri, **turunkan perlahan** | Naik |

Saiz tulisan selepas −10%:

| Elemen | Saiz |
|---|---|
| Hook (semua baris) | 56px |
| Pill / tajuk | 23.4px |
| Label | 27px |
| Chip | 13.5px |
| Nombor reps | 41px |

**Kiraan reps**: titik paling rendah kepala setiap rep, daripada MediaPipe Pose.

| Rep | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Saat | 1.03 | 2.58 | 4.10 | 5.80 | 7.35 | 8.90 | 10.60 | 12.12 | 13.68 | 15.27 | 16.85 |

## 5. Fail akhir

`renders/Hook-Raya-Squat-Front-Raise-FINAL-CRF14.mp4`:
- video H.264 CRF 14, 1080×1920, 60fps, SDR BT.709;
- 17.60s, kira-kira 20 Mbps, 44 MB;
- audio AAC disalin terus daripada sumber (MD5 audio sama, −42.5 LUFS).

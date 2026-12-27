# Transkrip & Log Suntingan v15: Hook + Infografik Squat + Front Raise

Brief: tambah headline hook dan infografik/pill sahaja.
- **Hook:** "Tahun baru gym penuh bau kepam, korang buat home workout je"
- **Infografik:**
  1. Otot yang dilatih (squat + front raise)
  2. Step by step
  3. Tips: mulakan tanpa beban dahulu, kemudian 1kg dan 2kg

Ikut format terkini (`docs/Format-Terkini-Dis-2026.pdf`, jenis *hook + infografik + pills*), dengan semakan klien
sejak v9: tulisan −10% dan kiraan reps kecil. Panel otot guna gambar anatomi realistik seperti v14.

## 1. Video sumber

`New Task` (Drive `1ij69hg5…`): 17.73s, 1080×1920, 60fps, SDR BT.709 (HEVC), audio AAC stereo −39.0 LUFS.

- Disediakan sebagai H.264 CRF 12. Audio disalin terus (MD5 sama).
- Dua shot: baju hitam 0–9.767s, baju putih 9.767–17.73s. Potongan, susunan dan kelajuan dikekalkan.

## 2. Transkrip

Whisper `large-v3` (Bahasa Melayu, VAD): **tiada percakapan**. Audio asal dikekalkan tanpa diubah. Tiada muzik dan tiada SFX.

## 3. Kedudukan

Kedudukan kepala dijejak dengan MediaPipe Pose setiap frame. Kepala bergerak dari y ≈ 170 (berdiri) hingga dagu y ≈ 1058
(bawah squat), pada x 400–660.

Semakan klien:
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
| 0.2–17.73s | **Hook** (klien: kekal sampai habis video), 2 baris dengan satu saiz (Anton 56px, outline hitam, Slam), dua warna putih + kuning: "TAHUN BARU GYM PENUH **BAU KEPAM,**" / "KORANG BUAT **HOME WORKOUT** JE" |
| 2.9–6.0s | Chip **OTOT YANG DILATIH**: gambar anatomi realistik depan dan belakang. Pill pink masuk satu demi satu dan menyalakan otot: Peha depan · Punggung · Peha belakang · Bahu depan · Core |
| 6.2–9.75s | Chip **STEP BY STEP** (lihat jadual di bawah) |
| 9.95–17.55s | Chip **TIPS PEMULA**: "Mulakan **tanpa beban** dulu, kemudian naik". Langkah: TANPA BEBAN (Mula sini) → 1KG (Langkah 2) → 2KG (Langkah 3) |
| 1.03–17.7s | Kotak kecil **REPS**, nombor naik 1 → 11 |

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
| Saat | 1.03 | 2.57 | 4.10 | 5.82 | 7.33 | 8.92 | 10.58 | 12.17 | 13.83 | 15.47 | 17.07 |

## 5. Fail akhir

`renders/Hook-Squat-Front-Raise-Home-Workout-FINAL-CRF14.mp4`:
- video H.264 CRF 14, 1080×1920, 60fps, SDR BT.709;
- 17.74s, kira-kira 16 Mbps, 36 MB;
- audio AAC disalin terus daripada sumber (MD5 audio sama, −39.0 LUFS).

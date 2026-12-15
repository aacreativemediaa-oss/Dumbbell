# Dumbbell video edits (HyperFrames)

Each edit lives in its own HyperFrames project folder (`video/`, `video-v2/`, … `video-v9/`, …).
Start new edits as a new folder; do not overwrite earlier versions.

## Format terkini (mandatory from 2026-12-15)

Full spec from the client: `docs/Format-Terkini-Dis-2026.pdf` ("Soft Kettlebell · Format terkini").
Read it before any new edit. Summary:

**Keep as original:** cuts, shot order, speed; voiceover/audio untouched (same LUFS as source);
footage colour. **Never add:** captions/subtitles, music, SFX, zoom, white flash, vignette, shake,
or any graphic the brief did not ask for.

**Two brief types**
- *Hook + infografik + pills*: headline hook, infographic panels and pills, timed to the VO.
- *"Hanya infografik latihan sahaja"*: only the infographic panels listed in the brief.
  No hook, no separate pills.

**Colours:** yellow `#FFE600` (keywords, chips, main pill) · neon green `#39FF14` (sub-headline
block, ✓ pills) · pink `#FF3D8B` (second keyword, muscles, questions) · red `#FF2D2D` (✕ only) ·
ink `#0B0B0B` (outline, shadow, panel). **Fonts:** Anton (headline, blocks, big numbers) and
Montserrat 800–900 (pills, chips, labels, infographic titles), uppercase. No emoji; draw icons.

**Text sizes (1080×1920)**

| Element | Font | Size |
|---|---|---|
| Headline hook (max 2 lines, black outline) | Anton | 80px |
| Sub-headline block (green/yellow box, 5px black border, 16px radius) | Anton | 38px |
| Exercise name block | Anton | 58px |
| Pills (4px black border, 6px black shadow, icon left) | Montserrat 900 | 26px |
| Infographic title | Montserrat 900 | 26px |
| Muscle pill inside a panel (pink, black border) | Montserrat 900 | 26px |
| Big number (set tile) | Anton | 64px |
| Variation label (DEEP / HALF …) | Anton | 30px |
| Chip label (yellow capsule, 2px letter spacing) | Montserrat 800 | 15px |

Long lines break into 2 lines rather than shrinking further.

**Infographic panel:** black 50% (`rgba(11,11,11,0.5)`), white 5px border, 30px radius, 882px wide
at x = 99. Yellow chip top-left as title. Items enter one by one; past items may dim to 45%.

**Position:** never cover a face (measure head position per shot from snapshots, including the
lowest squat). Usual band y ≈ 730–1350 (e.g. hook 960, panel 1060, pills 930); if the head is low,
move up to y ≈ 290. Pills stack left-aligned from x = 99, 16px gap. Nothing below y ≈ 1400.

**Timing & motion:** transcribe VO (Whisper large-v3) and bring each item in on the word that
says it; one VO sentence = one element. No two graphic groups overlap; each text holds long enough
to read. Animations: Slam (headline, 1.35→1, 0.3s), Stamp (sub-headline block, −2°), Pop-in
(panel 0.85→1, 0.36s; single pill; diagram item), Slide (pill list from left 60px), Pulse
(emphasised item), Fade out (whole group together).

**Files:** prepare footage as H.264 60fps CRF 12, audio untouched. Final: MP4 H.264 **CRF 14**,
1080×1920, 60fps, SDR BT.709, audio identical to source (check LUFS), ~25–33 Mbps, file name
`Tajuk-Video-FINAL-CRF14.mp4`. Show sample frames and wait for the client's OK before rendering.

Older typography rules (100/47/40/64/19 from 2026-11-22, and the −20/−10/−10% sizes in v7/v8) are
retired; `video/` … `video-v8/` keep the sizes they were made with.

## Workflow notes

- The Drive folder lists more than one page of files: always paginate (`nextPageToken`) before
  deciding what footage exists. A shared file link may point at a trashed file; check the folder
  for a newer upload with the same title.
- Transcribe every video (Whisper large-v3, `language="ms"`, VAD) and report it, even when there is
  no speech.
- The iPhone `IMG_*.MOV` files are HDR (HLG / Dolby Vision, BT.2020, 10-bit). Tone-map them to SDR:
  `zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`
  plus `-color_primaries bt709 -color_trc bt709 -colorspace bt709`. Their usable stereo audio is
  the AAC stream (`-map 0:a:1`, stream index 2); stream 1 is a 4-channel spatial track ffmpeg cannot decode.
  Render with `hyperframes render --sdr --video-frame-format png`; never let HDR auto-promotion
  happen (washed-out, too bright on phones). The `lv_0_*` files and the `New Task` uploads are already SDR.
- Rep timing: track the vertical centroid of the model's shirt colour per frame (lowest point = one
  rep) and confirm on frames; see `video-v4`/`video-v7`/`video-v8`.
- Run `npm run check` and look at `npx hyperframes snapshot` frames before rendering.

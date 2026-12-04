---
name: motion-engine
description: Membuat video iklan/explainer MP4 (voice-over, SFX, musik) dari komposisi Claude Design memakai motion-engine / Nayaka Engine (The Build Room). Pakai saat user minta bikin video dari zip Claude Design, menulis motion.config.mjs, naskah VO, cue SFX, musik rencana, render 9:16/4:5/1:1/16:9, atau menjalankan perintah `motion` (init, preset, speed, plan, apply, sfx, music, mix, render, check, shot, all).
---

# motion-engine (Nayaka Engine)

Zip komposisi Claude Design → MP4 lengkap dengan VO (ElevenLabs), SFX, dan musik.
Repo mesin: `C:\Users\Lenovo\Downloads\motion engine\motion-engine` (disebut `$ME`). CLI: `node $ME/bin/motion.mjs <perintah>`.

> Lisensi khusus member The Build Room: jangan unggah/bagikan repo atau isi skill ini ke publik atau non-member. Mengerjakan video untuk klien boleh. Baca `$ME/LICENSE`.

## Cek yang sudah ada DULU (hindari kerja 2x)
Untuk tiap permintaan, sebelum membuat sesuatu, cek di `$ME`: `motion preset` (gaya yang cocok), `motion stok <kata>` dan `bgm-stok/` (SFX/musik), `proyek/` (video serupa), lalu `IKLAN.md`. Pakai yang ada; generate baru hanya jika tidak ada atau tidak cocok.

## Suara bawaan (keputusan user, jangan diubah kecuali diminta)
Suara cowok SELALU **Pratama - Clear, Confident and Warm**, `voice_id: q8qwd1jY2jS3AWOBeq25` (Indonesian). Tulis di config: `suara: {id: 'q8qwd1jY2jS3AWOBeq25', ...}`. Jangan ganti ke suara lain, dan jangan ganti setelan suara bawaan, tanpa permintaan eksplisit dari user. Suara cewek belum ditetapkan: tanyakan bila perlu.
Catatan akun: paket ElevenLabs Free menolak suara Voice Library lewat API (402 `paid_plan_required`) termasuk Pratama. Bila akun masih Free, JANGAN ganti suara diam-diam: tawarkan upgrade atau suara premade gratis (mis. Liam `TX3LPaxmHKxFdv7VOQHJ`, Will `bIHbv24MWmeRgasZH58o`, Chris `iP95p4xoKVk53GoZ742B`) dan buat contoh dengar dulu. Video `kaos-natal` memakai Will atas pilihan user (hanya untuk video itu).

## Sebelum menulis apa pun
1. Baca `references/aturan-iklan.md` (ringkasan IKLAN.md) sebelum menulis naskah, musik, SFX, atau cue. Aturannya lahir dari kesalahan nyata.
2. Untuk detail yang tidak ada di ringkasan, buka `$ME/IKLAN.md` dan `$ME/README.md` (sumber asli, ada angka ukurnya).
3. Punya komposisi? Mulai `motion init`. Belum? Mulai dari preset (`references/preset.md`).

## Alur kerja
```bash
motion init <zip> proyek/<nama>      # bongkar, deteksi OM_SCENES, tulis kerangka config
motion speed <suara...>              # UKUR kecepatan suara DULU, baru tulis naskah
# sunting proyek/<nama>/motion.config.mjs (naskah, SFX, cue, musik)
motion all proyek/<nama>             # plan→apply→sfx→music→mix→render→check + laporan biaya
```
Langkah terpisah: `plan` (generate VO, hitung posisi/durasi) · `apply` (tulis durasi, jangkar, kapsi ke komposisi) · `sfx` · `music` · `mix` · `render` · `check` · `shot <detik...>` (cuplik frame tanpa render penuh) · `stok <kata>` (cari SFX) · `cost` · `voices`.
Rasio lain tanpa sunting config: `motion render --komposisi=<html> --keluaran=<x>.mp4`. Uji cepat: `--frames=60`.

Prasyarat: Node 20+, ffmpeg/ffprobe, unzip, Playwright Chromium, `ELEVENLABS_API_KEY` di `.env` (jangan commit/unggah). Detail: README "Pasang".

## Aturan keras (jangan diulang salah)
- **Komposisi = sumber kebenaran**, bukan brief. Baca `.jsx` yang didefinisikan di `component-from-global-scope`. Kalau `init` melaporkan array detik absolut, durasi scene TIDAK aman diubah (buka berkasnya, jangan percaya hitungan mentah: koordinat piksel ikut terhitung).
- **Sunting `.jsx` DAN `.jsx.asli`**; `apply` memulihkan dari `.asli`.
- **Ukur suara dulu** (`motion speed`): sebaran antar suara Indonesia >2×. Hitung kebutuhan durasi per SCENE, bukan per baris. Jangan menambal dengan `speed` (batas API 1,20; di v4 hampir tak menggeser durasi). Isi/kurangi waktu lewat naskah.
- **Musik pakai `rencana`** (composition_plan per bagian, dipatok ke perubahan suasana scene), bukan satu `prompt`. Jangan minta "sparse/quiet/patient" (jadi senyap); minta "steady and continuous, always present". Minta trek lebih panjang dari video; cek lubang.
- **SFX: `motion stok <kata>` dulu**, pakai `['nama','@stok/<id>']`; generate hanya jika tak ada. Hentakan terbesar dilapis empat (riser, whoosh-rev, impact, sub-drop) dan HANYA sekali per video. Tiap hentakan visual wajib punya bunyi. Whoosh transisi lembut (gain ~0,12).
- **Cue menempel ke baris VO** ditulis `P[no]`, bukan `C[scene]+n`.
- **Kapsi**: harus berbentuk `const caps = [{at: CUES.Scene + 0.00, text}]` (satu baris satu kapsi, tanpa `until`). Bentuk lain lolos `geserKapsi` dengan "0 kapsi" tanpa galat. Tag audio v4 (`[serious]`) tidak terbaca dan memanjangkan baris.
- **Pelafalan** lewat `lafal`; akronim `eja('CTWA')` → "C T W A". Kunci baris sulit dengan `dengar: /kata/i` pada kata tersulit (merek/slang), bukan kata mudah. `maks` per baris jika durasi ketat.
- **Frame 0 = sampul**: harus gambar selesai + sudah bergerak. Fade loop hanya di ujung belakang. Kapsi pertama dipaku di detik 0,00 tanpa fade. Jangan bekukan frame pembuka. Tetap isi `sampul`.
- **3 detik pertama adalah saringan**: pernyataan yang memutus scroll. CTA menyebut tombol + alasan, kata VO sama persis dengan teks tombol.
- **Rasio**: padatkan JARAK, jangan perkecil kanvas (pola `f()`/`V()`). Objek utuh diskala utuh. Satu `.jsx` untuk semua rasio via `window.OM_SIZE`, tiap rasio satu `.dc.html`; akar komponen `React.Fragment`. Komposisi tegak jangan dibuat 16:9.
- **Audio**: jangan turunkan `gainSFX` untuk menambal puncak; puncak dikalibrasi di mesin render. VO "nggak kedengeran" biasanya butuh tiga perubahan sekaligus (bed turun, ducking threshold, `gainVO`), diukur PER BARIS di pita 300 Hz–4 kHz.
- **Render berat**: bila mesin lain lebih kuat, `ssh` + `MOTION_HOST`; set `TMPDIR` ke disk (bukan tmpfs) agar Chromium tidak mati.
- **Gambar AI**: perkecil ke ~2× kotak tampilnya; satu klausa gaya untuk seluruh set; klausa produk hanya untuk gambar produk itu.
- **Video tutorial**: tonjolkan nilai inti fitur; gambar ulang dashboard pihak ketiga dari screenshot asli (`aset/ref-<vendor>/`) dengan data palsu; jangan klik tombol pembuat kredensial; ikon produk digambar SVG sederhana.

## Selalu tutup dengan `motion check`
Enam verifikasi (sampul frame 0, masking pita bicara, A/B bus SFX, jendela hening di MP4 final, transkrip balik VO, puncak/loudness). Jika ada yang gagal, sebut angkanya dan sebabnya; jangan diamkan, jangan sebut lulus. Bed a cappella / jeda musik yang disengaja memang dilaporkan bolong, jelaskan itu.

## Aturan baru yang kamu temukan
Tambahkan ke `$ME/IKLAN.md` beserta SEBAB dan angkanya (aturan tanpa sebab akan dilanggar).

## Tata letak berkas
Sumber video `proyek/<nama>/`; hasil `<merek>-<angle>-<rasio>.mp4`; tiap video punya `naskah.md` (VO per detik, teks layar, musik, SFX, angka mutu). Biaya ElevenLabs ±Rp11.500/video, total mesin ±4,5 menit (+1,7 menit per rasio tambahan).

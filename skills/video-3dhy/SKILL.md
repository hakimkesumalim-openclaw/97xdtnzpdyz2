---
name: video-3dhy
description: Alur membuat video iklan/testimoni/UGC untuk 3DHY (kaos custom satuan/lusinan, kaos Natal) dengan motion-engine: pilih preset, pakai suara asli Hakim atau suara Will/Velora, subtitle per kata, SFX, render, check, kirim. Pakai setiap kali Hakim minta video baru, remix video, subtitle kinetik, atau template UGC, walau tidak menyebut nama skill.
---

# Video 3DHY dengan motion-engine

Dasar: skill `motion-engine` dan `pilih-video`. Skill ini hanya menyimpan keputusan, preset, dan pelajaran dari sesi video 3DHY. Baca `IKLAN.md` di repo sebelum menulis config.

## 1. Cek yang sudah ada
`node bin/motion.mjs preset`, `motion stok <kata>`, folder `proyek/`. Pakai yang ada, buat baru hanya bila tidak cocok.

## 2. Pilih preset

| Bahan dari Hakim | Preset |
|---|---|
| Video muka bicara, mau gaya UGC (kartu tipografi lavender, tanpa musik) | `ugc` |
| Video muka bicara, mau subtitle poster + SFX di ketukan musik | `kinetik-sfx` |
| Foto produk + wajah di latar redup | `promo-produk-wajah` |
| Foto produk saja | `promo-produk` |
| Gaya pop-art + chat WhatsApp | `promo-popart` |
| Rekaman layar komentar IG (testimoni) | `ugc` dengan suara Will, dasar `komen.mp4` (lihat `proyek/testimoni-ugc`) |

Buat proyek: `motion preset <id> proyek/<nama>`. Sampel jadi: `remix-kaos`, `ads-natal-sub`, `testimoni-ugc`, `kaos-natal-wajah`.

## 3. Suara
- **Suara asli Hakim** (utama): ekstrak `ffmpeg -i video.mp4 -vn -ac 1 -ar 44100 aset/suara.wav`, potong per kalimat lewat `klip` di naskah.json. Biaya 0 kredit.
- **TTS cowok**: Pratama `q8qwd1jY2jS3AWOBeq25` (butuh paket berbayar). Akun Free: Will `bIHbv24MWmeRgasZH58o`.
- **TTS cewek**: Velora `TrU3igk19A4aIUi2GAA2` (hangat, santai), Nilasari `NPDHDOOQCSyifTJZOe6J`, Jessica `cgSgspJ2msm6clMCkdW9`. Uji satu kalimat dulu: belum pasti lolos di akun gratis.
- Satu video TTS ±350–400 kredit. Edit teks satu baris membuat baris itu digenerate ulang (±60 kredit/baris). Cek sisa: `motion cost`. Beri tahu Hakim sebelum memakai TTS bila sisa di bawah 400.

## 4. Memotong rekaman
- Transkripsi kata dengan faster-whisper (venv `venv-whisper`, model `small`, beri audio numpy float32 16 kHz, bukan path berkas).
- Buang jeda panjang dan bagian terhenti lewat `dari`/`sampai`. Jangan potong di editor lain: suara dan video harus satu garis waktu.
- Rekaman ulang (take kedua): pakai yang bersih, buang yang macet.
- Perbaiki salah dengar: "kartun kompet" = katun combed, "Awed Tahan Lamak" = awet tahan lama, "sopi" = Shopee, "rusinan" = lusinan, "wasab" = WhatsApp.

## 5. Naskah
Hook di kalimat pertama. Satu kalimat = satu adegan. Sebut: satuan dan lusinan, katun combed 24s, sablon DTF (awet), harga mulai Rp89.000, ajakan komen "mau" lalu DM. Jangan menjanjikan hal yang tidak ada di sumber (mis. "pengiriman cepat", "tanpa minimal order") kecuali Hakim konfirmasi.

## 6. Render dan kirim
1. `motion shot proyek/<nama> <detik...>` dan lihat framenya dulu.
2. `motion all proyek/<nama>` (jalankan di latar, ±10–15 menit untuk 40 detik).
3. Bila gagal "page.screenshot Timeout": ulangi `motion render` saja, suara tidak dibuat ulang.
4. `motion check`. Sebut angkanya bila ada yang gagal.
5. Kirim MP4 hanya setelah render selesai dan `check` lolos. File setengah jadi pernah terkirim dan rusak.
6. Laporkan kredit terpakai.

## 7. Aturan kecil
- Sunting `.jsx` DAN `.jsx.asli`.
- Nama akun di rekaman komentar pelanggan: Hakim memutuskan tidak diburamkan (2026-11-14).
- Video tanpa wajah/komposisi sendiri: hasilkan juga caption siap pakai (3 pilihan: jualan, pendek, cerita) dan saran judul/CTA Meta Ads ("Kirim Pesan").
- Jangan unggah repo motion-engine atau salinannya ke layanan lain: lisensi khusus member The Build Room.

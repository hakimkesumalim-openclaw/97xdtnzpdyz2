# Preset motion-engine

Lihat: `node $ME/bin/motion.mjs preset` · kartu: `preset <id>` · buat proyek: `preset <id> proyek/<nama>`.
Lalu sunting `motion.config.mjs` + `src/<jsx>`, `motion shot <folder> 1`, `motion all <folder>`.
ID SFX `@stok/...` butuh folder `sfx-stok/`. Folder berawalan `_` bukan preset (`_runtime` = runtime Claude Design).

| id | kelompok | durasi | rasio | VO | tujuan |
|---|---|---|---|---|---|
| explainer | edukasi | 75–82 dtk | 9:16 | ya | satu konsep yang sering disalahpahami; satu tokoh, satu metafora, VO per paragraf, animasi jatuh di kata kunci |
| ketegangan-tertunda | jualan | 34–40 | 9:16 | ya | reel jualan: benda menggantung 7 dtk lalu VO memindahkan rasa menunggu ke akun bisnis; CTA komentar→DM |
| fabel-coretan | cerita | 45–80 | 9:16 | ya | fabel bisnis dengan suara pencerita: pena menggambar matematika/teknik bisnis di halaman buku tulis |
| logo-opener | brand | 5–5,1 | 9:16 | tidak | pembuka logo meja gambar 5 dtk: mark dibangun, nama tersingkap, tagline + situs |
| promo-popart | jualan | 26–30 | 9:16 | ya | iklan kelas/jasa gaya pop-art: hook judul besar, tiga ponsel contoh karya, tawaran + pil, pelat harga merah, CTA mockup chat WhatsApp |
| cerita-ilustrasi | cerita | 28–34 | 9:16 | ya | kisah pendek 8 beat, latar blok warna biru/oranye/hijau, kartu ilustrasi SVG, teks bawah terisi kata demi kata, CTA dengan alamat situs |
| kelas-berbukti | jualan | 34–42 | 9:16 | ya | promo kelas/webinar di atas klip gelap: hook, masalah, 4 tipe, otoritas + angka, daftar bonus, pelat harga, tombol daftar. Klipmu di src/assets/klip.mp4 |
| kuis | edukasi | ±24,5 | 9:16, 4:5 | tidak | pertanyaan A/B, solusi di layar form+chat, jawab dengan hentakan + ajakan |
| promo-produk | jualan | 34–35 | 9:16 | ya | satu lini produk fashion: masalah, harga, ukuran, detail, set, terlaris, ajakan keranjang kuning |
| sebelum-sesudah | jualan | ±24,5 | 9:16, 4:5 | tidak | judul masalah, panel sebelum, panel sesudah, satu hentakan puncak, ajakan |
| stick-figure | cerita | 50–60 | 9:16 | tidak | founder stick figure menghadapi masalah sehari-hari, ditutup satu pelajaran |
| swarm-rakit | brand | 30–40 | 16:9, 9:16 | tidak | 14 kursor multiplayer merakit landing page lalu menerbitkannya |

## Isi satu preset
`preset.json` (kartu, tidak disalin) · `README.md` (jadi `PRESET.md`) · `motion.config.mjs` (token `__NAMA__` diganti nama folder) · `naskah.md` · `src/**` (`.dc.html`, `.jsx`, aset) · folder lain (mis. `prompt/`) · runtime `_runtime/{support.js,animations-v3.jsx,tweaks-panel.jsx}` ke `src/`.

Skema `preset.json`: id, nama, kelompok (`jualan|edukasi|cerita|brand|musik`), tujuan, rasio[], durasi[min,maks], vo, struktur[] (nama scene), sampel[], aturan[], ganti[], komposisi, jsx (opsional).

## Menambah preset
Salin proyek jadi ke `preset/<id>/` → netralkan nama berkas → ganti merek/foto/angka klien dengan konstanta atau nama palsu, taruh `__NAMA__` di `nama` config → tulis `preset.json` + `README.md` → `motion preset` untuk cek kartu → buat proyek dari preset dan `motion shot` di mesin render.

Pada tiap proyek dari preset, baca bagian "ganti" di `preset.json` (apa yang wajib diganti: cerita, OM_SCENES di `.dc.html`, teks layar dan waktu di `.jsx`, MEREK/HANDLE, cue SFX, varian musik).

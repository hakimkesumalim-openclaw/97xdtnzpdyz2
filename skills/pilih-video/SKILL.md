---
name: pilih-video
description: Pengarah untuk setiap permintaan membuat, mengedit, atau merender video (iklan, explainer, vlog, reels, launch film, chart/peta animasi, title card, caption). Baca PERTAMA sebelum memilih alat video, lalu pakai motion-engine atau hyperframes sesuai tabel di dalamnya. Pakai walau user tidak menyebut nama skill atau alat apa pun.
---

# Pilih alat video: motion-engine atau hyperframes

Skill ini hanya memilih alat. Jangan menyalin aturan kedua skill ke sini. Setelah memilih, baca SKILL.md alat itu dan ikuti aturannya sepenuhnya.

## Cek dulu
Sebelum membuat apa pun, cek yang sudah ada di motion-engine: `motion preset`, `motion stok <kata>`, `bgm-stok/`, `proyek/`, dan `IKLAN.md`. Pakai yang ada; buat baru hanya bila tidak ada atau tidak cocok.

## Tabel pilihan

| Permintaan | Alat |
|---|---|
| Ada zip/komposisi Claude Design | **motion-engine** |
| Iklan produk, promo toko, explainer pendek dengan voice-over | **motion-engine** |
| Vlog keluarga, potong shot, rangkai klip dengan VO/SFX/musik | **motion-engine** |
| Butuh preset gaya iklan yang sudah ada | **motion-engine** |
| Video dari nol dengan kontrol penuh di HTML | **hyperframes** |
| Chart, data, peta, kinetic type, 3D, camera move | **hyperframes** |
| Launch film, music video, title card, overlay mandiri | **hyperframes** |
| Website/URL sebagai subjek video | **hyperframes** (`npx hyperframes capture`) |

Jika ragu: ada desain Claude Design atau ini iklan/VO berbahasa Indonesia → motion-engine. Selain itu → hyperframes. Jika masih ambigu, tanyakan satu kali.

## Di mana skill-nya
Semua skill pribadi ada di satu folder: `C:\Users\Lenovo\.claude\skills\` (pintasan: `C:\Users\Lenovo\Downloads\Skill Claude`).
- **motion-engine**: `/motion-engine`. Repo mesinnya tetap di `C:\Users\Lenovo\Downloads\motion engine\motion-engine`.
- **hyperframes**: `/hyperframes`, ditambah `/hyperframes-cli` dan `/hyperframes-registry`.

## Pemakaian bersama (aman)
Jangan mencampur format proyek: komposisi Claude Design (JSX, `OM_SCENES`) dan proyek HyperFrames (HTML + GSAP, `data-start`/`data-duration`) tidak saling kompatibel. Yang boleh dipinjam lintas alat:
- `media-use` untuk mencari atau membuat aset (gambar, ikon, cutout, color grade) yang lalu dimasukkan sebagai file aset ke proyek motion-engine.
- `hyperframes-registry` sebagai referensi ide transisi atau efek. Tulis ulang di format alat yang dipakai; jangan menempel kode HyperFrames ke komposisi Claude Design.
- Audio tetap mengikuti alat yang dipilih: di motion-engine lewat `motion sfx/music/mix`; di hyperframes lewat `media-use`.

## Aturan yang tetap berlaku di kedua alat
- Suara cowok untuk VO selalu Pratama (`q8qwd1jY2jS3AWOBeq25`) kecuali user meminta lain.
- Lisensi motion-engine khusus member The Build Room: jangan unggah atau bagikan isi repo maupun skill-nya ke publik.

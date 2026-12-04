# Cara membuat website contoh 1 halaman dari Instagram klien (Silver dan Gold)

Langkah teknis untuk website contoh satu halaman (landing, ala Linktree, atau semi website + katalog). Isi dan struktur paket ada di `silver.md` / `gold.md`; file ini hanya "cara"-nya. Jawab Bahasa Indonesia, singkat, fokus insight. Jangan mengarang data.

(Dulu skill terpisah `website-skill`, digabung ke sini 2026-11-25.)

## 1. Baca akun (browser Chrome user)
- Tab IG yang terbuka: `get_page_text` + screenshot. Catat nama, bio, jumlah post/follower, highlight.
- Bio terpotong: klik "more". Link bio "and N more": klik tombolnya, popup menampilkan semua link (WA, TikTok, dll).
- Linktree: buka `linktr.ee/<nama>`, ambil link dengan `read_page` filter interactive (href tampil). `javascript_tool` memblokir output yang berisi query string, jadi jangan ambil href lewat JS.
- Caption produk: baca `img.alt` dari `main a img` (naturalWidth > 300), potong `.slice(0,120)` per item. Output JS yang panjang terpotong, jadi ambil sedikit-sedikit. Alt kadang tidak cocok persis dengan foto, cek visual.
- Analisa singkat: kekuatan, kelemahan link bio (isi link, harga, kontak, konsistensi tagline), lalu rekomendasi.

## 2. Ambil foto contoh (user mengizinkan, hanya sebagai contoh)
- Scroll grid agar gambar termuat. Instagram memvirtualisasi DOM, jadi daftar `main a img` berubah saat scroll. Simpan di `window.__imgs` saat grid yang diinginkan sedang termuat.
- Buat lembar kontak: overlay `position:fixed; inset:0` berisi thumbnail bernomor, screenshot, pilih indeks (produk jelas, latar bersih, minim teks dan nama pelanggan).
- Tiap foto: tampilkan satu `<img>` overlay `100vw x 100vh; object-fit:contain; background:#000` dengan `src = imgs[k].currentSrc`, lalu `computer screenshot` dengan `save_to_disk:true`. Jangan pakai aksi `zoom` pada tile grid, hasilnya hanya ~177px.
- Crop dengan PIL (`python3 -I`) dari path screenshot ke area gambar (ukur batas kiri/kanan dari screenshot, abaikan scrollbar di kanan). Hasil sekitar 400x536. Cek hasil crop dengan Read.
- Hapus overlay setelah selesai. Jangan navigasi pergi dari grid di tengah pengambilan.
- Foto kecil, hanya untuk contoh. Ingatkan user untuk minta file asli klien.
- Jangan unggah foto klien ke artifact yang berstatus publik. Cek `get_artifact.read` dulu. Layanan artifact tidak bisa mengubah sharing, user yang mengubahnya.

## 3. Bangun website (1 file `index.html`, foto tertanam base64)
- Tulis `template.html` dengan placeholder `{{img:nama}}`, lalu skrip Python mengganti dengan `data:image/jpeg;base64,...`. Satu file mandiri, mudah dikirim dan di-deploy.
- Tiga bentuk yang pernah diminta:
  - Landing page lengkap: hero, produk/katalog, hadiah/cerita, cara order, footer.
  - Halaman link ala Linktree: satu kolom (max 480px), monogram/logo, tagline, lokasi, 3 foto, tombol WhatsApp besar dengan nomor, Instagram dan TikTok. Hanya WA dan social media, jangan ribet.
  - Semi website: hero berlatar foto produk (foto di-blur sebagai latar + foto tajam di samping), katalog 5-6 kartu, cara pesan 3 langkah, kontak.
- Warna latar diambil dari foto produk: sampel dominan dengan PIL (`quantize`), pakai cokelat/hijau/krem dari foto, tombol utama kontras tinggi.
- Link: WhatsApp `https://wa.me/62...?text=<pesan awal ter-encode>` (08xx menjadi 628xx), tampilkan juga nomor sebagai teks. Marketplace/GrabFood pakai link asli dari Linktree klien. Tiap kartu menu punya link WA dengan nama menu di pesan.
- Teknis: font Google Fonts; tanpa emoji (ikon SVG inline); target sentuh >= 44px; `img` dengan `width/height` wajib diberi `height:auto` + `aspect-ratio` di CSS (kalau tidak, gambar tertarik tinggi); jangan beri `flex-grow` ke label kecil di kartu (judul jadi tidak sejajar); tombol WhatsApp mengambang di HP; responsif lewat flex-wrap/grid auto-fit.
- Isi hanya fakta dari IG/Linktree. Yang tidak diketahui (harga, alamat) diberi placeholder `[ALAMAT]` atau diarahkan ke WA. Jangan karang testimoni, ke "Lihat feedback di Instagram". Copy turunan dari nama produk (bukan caption) harus ditandai ke user untuk dikonfirmasi.

## 4. Cek hasil
- Render dengan `google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --window-size=390,H --screenshot=...` (HP) dan `1280,H` (desktop), lalu Read gambarnya. Perbaiki bug visual sebelum kirim.

## 5. Kirim dan deploy
- Zip: `index.html` + `foto/` (arsip foto) + `README.txt` (cara deploy, cara ganti nomor/katalog, catatan, link final). Zip dengan Python (path `/`), lihat `cloudflare.md` bagian 1. Kirim dengan `SendUserFile` (display attach). Untuk preview cepat, kirim HTML tunggal dengan display render.
- Deploy utama: **Cloudflare Pages**, ikuti `cloudflare.md`. Pola subdomain: `<nama-instagram-customer>.hakimdigital.my.id`, bukan nama paket.
- Cadangan: **Vercel**, ikuti `vercel.md` bila Hakim memintanya.
- Revisi: kirim `index.html` baru lalu redeploy ke project yang sama (`cloudflare.md` bagian 5).

## Balasan akhir
Ringkas: file apa yang dikirim, apa yang ada di halaman, daftar hal yang perlu dicek user (data yang diturunkan dari nama, harga/alamat kosong, foto kecil dan bertema musiman). Tanpa merekap langkah kerja.

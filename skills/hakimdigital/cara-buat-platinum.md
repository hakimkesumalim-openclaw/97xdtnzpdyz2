# Cara membuat website contoh Platinum (landing page + katalog + keranjang ke WhatsApp)

Langkah teknis untuk website contoh Platinum ala hayazushi (sumber dari Instagram klien dan link Canva). Isi dan cakupan paket ada di `platinum.md`; file ini hanya "cara"-nya. Jawab Bahasa Indonesia, singkat, fokus insight. Jangan mengarang data (harga, alamat, testimoni, nomor).

(Dulu skill terpisah `website-platinum`, digabung ke sini 2026-11-25.)

Trigger: "website platinum", "landing page seperti hayazushi", website + katalog dari Instagram klien, kadang disertai link Canva klien.

## 1. Bahan (browser Chrome user, tab yang sedang terbuka)
- **Instagram**: `get_page_text` + screenshot. Klik "more" di bio lewat klik layar (bukan JS), baca `header.innerText`. Link bio "and N more": klik, popup memuat semua link. Caption produk: `img.alt` dari `main a img` (naturalWidth > 300), `.replace(/\n+/g,' ').slice(0,75)`, ambil sedikit-sedikit (output JS terpotong). Nomor WA/email sering ada di caption, bukan bio.
- **Referensi hayazushi** (`hayazushi.hakimdigital.my.id`): buka lewat browser, baca teksnya. Struktur: header sticky + keranjang, hero serif dengan kata italic emas, statistik, marquee, pilihan andalan, menu book bertab, hampers/catering berfilter dengan tombol "+ Pesan", promo, order online, lokasi, keranjang drawer yang mengirim pesanan via WhatsApp.
- **Canva view**: `get_page_text` mengembalikan teks halaman aktif (judul, harga, isi set, syarat), jadi cukup untuk data. Pindah halaman dengan klik tombol panah (44,511); tombol keyboard tidak jalan kalau fokus di slider. Tunggu ~5 detik setelah navigasi. Viewer bisa gagal di `browser_batch` pertama; ulangi satu per satu lalu batch lagi.
- Cocokkan data teks dengan screenshot (ejaan nama produk sering beda antara teks dan tampilan; tandai untuk dikonfirmasi).
- Tab tambahan hanya bila perlu dua halaman terbuka; sebut judulnya ke user, tutup setelah selesai.

## 2. Foto
- **Instagram**: simpan `window.__imgs`, buat lembar kontak overlay bernomor, pilih foto bersih (tanpa teks besar). Tiap foto: overlay `<img>` 100vw x 100vh `object-fit:contain`, `computer screenshot` dengan `save_to_disk:true` TANPA parameter `scale` (scale ikut menyimpan versi kecil). Crop dengan PIL (`python3 -I`): gambar 3:4 berada di sekitar x 148-577 pada viewport 738x536. Hapus overlay setelah selesai.
- **Canva**: zoom kembali ke Fit tiap pindah halaman. Per halaman: klik ikon zoom (1225,511), seret slider (909,460) ke (960,460) (~175%), scroll ke atas, screenshot, scroll ke bawah, screenshot. Crop foto per produk; potong sebelum label "1pax Available"/SOLD (jangan ikutkan stok basi) dan geser tepi kiri crop dari kursor mouse. Upscale 2x LANCZOS.
- Foto kecil dan hanya untuk contoh; ingatkan user minta file asli klien. Jangan unggah foto klien ke artifact publik.

## 3. Bangun (2 file mandiri: index.html + katalog.html)
Pipeline di folder kerja: `common.css`, `common.js`, `partials.html` (header, drawer keranjang, footer), `index.tpl.html`, `katalog.tpl.html`, `build.py` (ganti `{{css}} {{js}} {{header}} {{footer}} {{cartui}} {{data}}` dan `{{img:nama}}` -> base64). Satu daftar produk di `build.py` menjadi `window.PRODUCTS` di kedua halaman; index hanya menyertakan gambar produk yang tampil.
- Palet dari materi klien (mis. krem, teal, merah tua dari Canva) + hero gelap + aksen emas; font Playfair Display + Manrope; ikon SVG inline, tanpa emoji; target sentuh >= 44px; `img` dengan width/height diberi `height:auto` + `aspect-ratio`.
- index.html: hero + statistik, marquee, koleksi (foto IG, tombol tanya WA), pilihan produk, promo (pakai syarat asli klien), cara pesan + ketentuan, corporate, lokasi (tautan Google Maps dari alamat), footer, tombol WA mengambang.
- katalog.html: semua produk dari katalog klien (harga, isi set, stok, SOLD), filter (semua, ready, rentang harga), urutan harga, catatan ketentuan, koleksi lain "tanya via WA", tautan katalog resmi.
- Keranjang: localStorage dalam try/catch, jumlah dibatasi stok katalog, mode "Online (WA) + biaya admin" vs "Offline Store" bila klien punya aturan itu, total, lalu `wa.me/62...?text=` berisi rincian. Konstanta `WA_NUMBER` dan `ADMIN_FEE` di paling atas script.
- Drawer yang disembunyikan harus `visibility:hidden` dan bayangan hanya saat terbuka (kalau tidak, bayangan bocor di tepi kanan).
- Isi hanya fakta dari IG/Canva. Yang tidak diketahui: placeholder atau arahkan ke WA. Jangan karang testimoni. Copy turunan (pengantar hero, cara pesan) ditandai ke user. Footer: "Contoh website, bukan situs resmi".

## 4. Cek
- Render headless: `google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --window-size=390,H|1280,H --screenshot=...`, potong gambar dan Read; perbaiki bug visual.
- Uji fungsi dengan salinan HTML + script uji (`--virtual-time-budget=4000 --dump-dom`): tambah ke keranjang melebihi stok, item SOLD, total online vs store, filter, urutan, isi pesan WA.

## 5. Kirim dan deploy
- Zip: index.html, katalog.html, foto/ (arsip), README.txt (deploy, ganti WA/biaya admin/produk, catatan, link final). Zip dengan Python (path `/`), lihat `cloudflare.md` bagian 1. `SendUserFile` zip (attach) + index.html (render) untuk preview.
- Deploy utama: **Cloudflare Pages**, ikuti `cloudflare.md`. Pola subdomain: `<nama-instagram-customer>.hakimdigital.my.id`. Bagikan link production, bukan Netlify, bukan link artifact claude.ai.
- Cadangan: **Vercel**, ikuti `vercel.md` bila Hakim memintanya.

## Balasan akhir
Ringkas: file yang dikirim, isi halaman, hasil uji, dan daftar yang perlu dicek user (nomor WA dari mana, ejaan nama, stok per tanggal katalog, resolusi foto, copy turunan). Tanpa rekap langkah kerja.

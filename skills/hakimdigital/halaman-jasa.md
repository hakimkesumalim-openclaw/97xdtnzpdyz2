# Halaman jasa hakimdigital (index.html dan index-en.html)

Situs: https://hakimdigital.my.id. Dua versi: `index.html` (Indonesia) dan `index-en.html` (Inggris). Setiap perubahan dilakukan di kedua file, lalu deploy (lihat `deploy.md`).

## Isi halaman
- Hero: judul muncul kata demi kata, tombol "Pilih Paket", statistik "N+ Contoh desain website" (otomatis dihitung dari jumlah kartu portofolio, tidak perlu diubah manual), pita nama portofolio bergerak (marquee). Jendela browser di hero sudah dihapus karena kosong saat dibuka dari file lokal.
- Sebelum & Sesudah (letaknya tepat di bawah hero dan pita nama, sebelum Layanan): geseran perbandingan dengan tab Hayazushi, Dapoer, CLA Distributor, dan PlayNest. Pilihan contoh berupa dropdown `<select id="baSel">` (bukan tab), jadi contoh baru berapa pun tetap muat. Bagian Sesudah selalu tampil sebagai layar HP (bingkai 380px, iframe 390px lebar, rasio 390:560), bukan desktop.
- Layanan: 4 kartu (Desain Eksklusif, Cepat & Ringan, Siap Konversi, Sekali Bayar).
- Paket & Portofolio: slideshow tab Silver | Gold | Platinum. Klik kartu membuka pratinjau layar penuh dengan tombol Desktop | HP.
- Form order, proses 4 langkah, kartu Instagram penutup, footer.
- Tombol bahasa ID | EN di pojok kanan atas, posisi `absolute`.

## Harga dan portofolio (ubah di kedua file)
Harga ada di `.tierhead` tiap paket. Contoh per paket:
- Silver: Dapoer, Fresh Bites, CLA Distributor, PlayNest
- Gold: Eono.id, Helen, CKA, 21Nest
- Platinum: Hayazushi, The Line Home

Setiap kartu berlabel "Contoh Desain". Angka statistik hero dan pita nama (marquee) dibuat otomatis oleh skrip di akhir halaman dari semua `.work .proj h3`, jadi cukup menambah kartu.

## Tambah card portofolio baru (prosedur ringkas, jangan buat ulang skill)
Bahan dari Hakim: alamat situs (sudah online di `<nama>.hakimdigital.my.id` atau filenya), paket (Silver/Gold/Platinum), dan alamat "Sebelum" (Linktree/Instagram/screenshot).
1. Pastikan situs contoh hidup: `curl -sL -o /dev/null -w "%{http_code}" https://<nama>.hakimdigital.my.id` harus 200. Bila belum ada, deploy dulu lewat `cloudflare.md`. Nama project Cloudflare bisa acak (misal `small-term-be91` untuk playnest), cari lewat dashboard Workers & Pages, domainnya tertera di kartu project.
2. Di `cloudflare-deploy/hakimdigital/index.html` dan `index-en.html`, salin satu baris `<a class="proj rv" ...>` di tier yang sesuai (dalam `<div class="work">`), ganti alamat (href dan src iframe), `title`, dan teks `<h3>`. Tidak perlu mengubah angka statistik atau marquee.
3. Before/After: ambil tangkapan layar "Sebelum" (lihat bagian Before/After), simpan sebagai `img/before-<kunci>.png`, tambah `<option value="<kunci>">` di `#baSel` dan entri `<kunci>:[gambar, url-situs]` di objek `M`, di kedua file. Instagram diblokir jendela login: minta Hakim kirim screenshot.
4. Uji: `msedge --headless=new --dump-dom file:///...index.html` harus menampilkan `N+` yang benar dan nama baru. Zip ulang folder (tanpa file `.bak`), deploy lewat `cloudflare.md` bagian redeploy, cek alamat live.
5. Perbarui daftar contoh per paket di atas dan catat di memori bila perlu.

## Before/After
Kiri: tangkapan layar Linktree (dipotong ke kolom kartu HP, 590x800 dari tangkapan 1280x800 dengan crop x=345..935) atau Instagram klien (`img/before-hayazushi.png`, `img/before-dapoer.png`, `img/before-cladistributor.png`, `img/before-playnest.png`). Kanan: situs contoh di iframe. Linktree dan Instagram tidak bisa di-iframe, jadi ambil tangkapan layar dengan Edge headless:

`msedge --headless=new --window-size=1280,800 --virtual-time-budget=8000 --screenshot=file.png URL`

Instagram biasanya menampilkan jendela login sehingga hasilnya tidak layak. Minta Hakim menyimpan screenshot sendiri. Fresh Bites menunggu `img/before-freshbites.png`. Linktree CLA (`linktr.ee/CLADISTRIBUTOR`) berhasil diambil dengan Edge headless (`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`, tambahkan `--hide-scrollbars`, ukuran 1280x800). Contoh baru: tambah `<option value="<kunci>">` di `#baSel` dan entri `<kunci>:[gambar, url-situs]` di objek `M` pada skrip, di kedua file.

## Catatan uji
- Iframe situs contoh tidak tampil bila halaman dibuka dari file lokal. Uji lewat alamat online.
- Uji lebar 375px: `scrollWidth` sama dengan lebar layar.
- Simpan cadangan sebelum mengubah dengan regex. Regex penghapus blok HTML harus berhenti tepat di penutup blok itu.

## Kecepatan (sudah dioptimasi 2026-11-19, jaga saat mengubah halaman)
- Iframe contoh (kartu `.work .proj` dan `#baIf`) memakai `data-src`, bukan `src`. Skrip IntersectionObserver di akhir halaman mengisi `src` saat kartu mendekati layar. Jangan kembalikan `src` + `loading="lazy"`: terbukti semua 11 situs tetap termuat saat halaman dibuka (load 3,7 dtk, kini 1,9 dtk, iframe awal 0).
- Kartu baru: salin kartu lama yang sudah memakai `data-src`, jangan buat dengan `src`.
- Gambar memakai WebP (`img/*.webp`), bukan PNG. Ambil tangkapan PNG, lalu ubah dengan Pillow (`quality=82, method=6`), pasang `.webp` di HTML/JS.
- Font di-host sendiri di `fonts/` (Fraunces dan Inter, subset latin, woff2) dengan `@font-face` dan `<link rel="preload">`; tidak ada panggilan ke Google Fonts.
- File `_headers` di akar folder mengatur cache: `/fonts/*` setahun (immutable), `/img/*` seminggu. Ikut di dalam zip.


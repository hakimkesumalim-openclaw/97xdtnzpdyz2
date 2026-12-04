---
name: 3dhyofficialstore-com
description: Alur kompres dan pasang gambar baru ke website 3dhyofficialstore.com (banner promo, foto testimoni, gambar produk/katalog, daftar harga, panduan ukuran). Gunakan setiap kali pemilik toko 3DHY mengirim gambar untuk dipasang di website, minta ganti/tambah banner, upload testimoni, atau bertanya apakah gambar sudah dikompres, walau tidak menyebut kata "skill" atau "compress". Gambar selalu dikonversi ke WebP yang ringan tapi tetap tajam.
---

# Gambar website 3DHY

Website 3DHY dibuka pembeli lewat HP, jadi gambar harus ringan. Tapi banner dan produk adalah dagangan, jadi kompres tidak boleh membuat teks, warna, atau wajah menjadi buram. Pemilik toko berkata: "selalu compress ya" dan "tp tetap jaga kualitas". Dua-duanya berlaku bersamaan.

Balas pemilik dalam Bahasa Indonesia, singkat.

## Lokasi

- VPS `43.134.88.27`, SSH port `42022`, user `ubuntu`, key `C:\Users\Lenovo\.ssh\id_3dhy_vps`.
- Root situs `/srv/3dhy/` (statis, nginx + Cloudflare). Admin Node di `/srv/3dhy/admin/` (systemd `3dhy-admin`, 127.0.0.1:8787).
- Gambar di `/srv/3dhy/img/`: `banner-*.webp`, `testimoni/`, `harga/`, `panduan/`.
- Data: `data/toko.json` (banner), `data/testimoni.json`, `data/katalog.json`.
- File asli jangan dihapus: arsipkan ke `/home/ubuntu/arsip-gambar/` (tidak bisa buat folder di `/srv`).
- ffmpeg dan ffprobe ada di laptop dan VPS. ImageMagick dan PIL tidak ada.

## Aturan kompres

- Format WebP, `-map_metadata -1`, dimensi tidak pernah dibesarkan.
- Kualitas 80-86. Jangan di bawah 78. Gambar bertulisan (banner, panduan ukuran/warna, daftar harga) pakai 84-86.
- Jangan perkecil di bawah ukuran tampil. Banner maksimal 2000 px sisi terpanjang.
- Lihat hasilnya sebelum dipasang (teks masih terbaca, wajah tidak pecah). Kalau ragu, naikkan kualitas, jangan turunkan.

```bash
ffmpeg -y -i asli.png -vf "scale='min(2000,iw)':-2" -c:v libwebp -quality 84 -map_metadata -1 banner.webp
```

Untuk membatasi sisi terpanjang tanpa membesarkan: `scale='min(N,iw)':'min(N,ih)':force_original_aspect_ratio=decrease`.

## Jalur termudah: menu admin

Menu admin **Testimoni** dan **Banner** (halaman admin 3DHY) sudah mengompres otomatis di browser dan di server. Kalau pemilik bisa upload sendiri, arahkan ke sana. Pakai alur manual di bawah kalau saya yang memasang.

## Alur manual

1. Kompres di laptop (lihat di atas), cek hasilnya.
2. Salin ke VPS lewat `scp -P 42022 -i <key>`.
3. Backup file yang akan diubah di VPS: `cp file file.bak-<nama>-$(date +%Y%m%d%H%M%S)`.
4. Ubah JSON/HTML, validasi JSON (`python3 -m json.tool`).
5. Kalau mengubah `app.js`, `gaya.css`, `panduan-kaos.js` atau `admin.js`, naikkan angka `?v=` di `index.html` supaya cache Cloudflare dan browser tidak menahan versi lama.
6. Arsipkan file asli ke `/home/ubuntu/arsip-gambar/`.
7. Verifikasi di browser (lihat bawah).

## Testimoni

Dua ukuran per foto: `img/testimoni/<id>-k.webp` (sisi terpanjang 720, q78) dan `<id>-b.webp` (1280, q80). `<id>` huruf kecil dan tanda hubung, mis. `oranye-tangga`.

Entri di `data/testimoni.json`, diletakkan sebelum entri `foto` pertama:

```json
{"id":"oranye-tangga","tipe":"foto","ket":"Kaos huruf kompak","w":682,"h":720}
```

`w`/`h` adalah dimensi file `-k`. Samakan field lain dengan entri `foto` yang sudah ada (lihat entri tetangga sebelum menulis).

## Banner

File `img/banner-<nama>.webp` (maks 2000 px). Banner baru ditaruh paling depan di array `banner` pada `data/toko.json`:

```json
{"judul":"Flash Sale 11.11","gambar":"img/banner-1111-v2.webp","lebar":1774,"tinggi":887,
 "sampai":"2026-11-17","promo":"1111",
 "whatsapp":"Halo 3DHY, saya mau ikut promo Flash Sale 11.11.",
 "alt":"Deskripsi singkat isi banner"}
```

- Klik: pakai `whatsapp` (teks pesan; situs membuat link `/wa?dari=web&text=...`) atau `tautan` (`#/…` atau `https://…`). Pilih salah satu.
- `sampai` (YYYY-MM-DD): banner otomatis hilang sesudah hari itu berakhir (WIB).
- `promo` (angka): memicu event Pixel `Promo<kode>_Lihat` dan `Promo<kode>_Klik` untuk retargeting. Pemilik membuat audience Meta sendiri.
- Isi `lebar`/`tinggi` dari dimensi asli file (cek dengan `ffprobe`).
- Ganti gambar banner: pakai nama file baru (mis. `-v2`) supaya cache tidak menahan gambar lama; file lama biarkan.
- Pastikan teks promo di gambar cocok dengan aturan harga di checkout. Banner "Diskon Rp11.000/kaos" belum punya diskon nyata di checkout; ingatkan pemilik kalau menyangkut janji harga.

## Produk, harga, panduan

- `img/harga/*.webp` dipakai `daftar-harga/index.html`; `img/panduan/*.webp` dipakai `panduan-kaos.js` yang menyusun path secara dinamis. Cari semua pemakaian dengan grep sebelum menyimpulkan sebuah gambar tidak terpakai, karena path dibangun lewat kode.
- Ganti ekstensi `.png`/`.jpg` ke `.webp` dan ubah rujukannya sekaligus.

## Verifikasi

- Buka situs di browser bawaan dan cek lebar HP (375) dan desktop. Gambar lazy bisa terbaca 0x0; cek dengan `fetch` + `createImageBitmap`.
- Konfirmasi file terbaca dari luar: `curl -sI https://3dhyofficialstore.com/img/...` harus 200 dan `content-type: image/webp`.
- Laporkan ke pemilik: ukuran sebelum/sesudah (KB) dan bahwa kualitas sudah dicek.

## Hati-hati

- Restart `3dhy-admin` mengeluarkan semua sesi login admin (normal).
- Upload lewat nginx dibatasi 12 MB (`client_max_body_size`).
- Jangan menimpa file produksi tanpa backup; jangan hapus file asli.

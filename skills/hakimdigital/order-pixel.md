# Form order, kode order, Spreadsheet, dan Meta Pixel

## Form order
- Field: Nama, WhatsApp, Kebutuhan, Paket (hanya Silver / Gold / Platinum)
- Kode order unik: awalan paket + tanggal + 4 angka acak, misalnya `SLV-261116-4821`, `GLD-...`, `PLT-...`
- Selama `ORDER_URL` di HTML belum diisi, form membuka WhatsApp 08116095777 (`wa.me/628116095777`) dengan pesan terisi (kode, nama, WhatsApp, paket, kebutuhan).
- Kalau `ORDER_URL` berisi URL Apps Script, data dikirim ke Google Spreadsheet.

## Google Spreadsheet
Kode skrip ada di `apps-script.gs`. Kolom baris 1: Waktu, Kode, Nama, WhatsApp, Kebutuhan, Paket. Langkah: buat Spreadsheet, Extensions lalu Apps Script, tempel skrip, Deploy lalu New deployment (Web app, Execute as Me, akses Anyone), salin URL `/exec` ke `ORDER_URL` di kedua file HTML.

## Meta Pixel
Pixel `digitalproduct` ID `1502576001152686` (akun iklan Hakim Kesuma, bisnis Mengantar 2) terpasang di kedua halaman.
- `PageView`: tiap halaman dibuka
- `AddToCart`: klik tombol Pilih paket
- `Lead`: kirim form, membawa kode order

Jangan memakai pixel "Fashion 3DHY Collections", datanya milik toko 3DHY. Pixel baru tidak bisa dibuat lewat koneksi Meta Ads di sini, buat manual di Events Manager. Pixel melacak pengunjung, pertimbangkan pemberitahuan privasi.

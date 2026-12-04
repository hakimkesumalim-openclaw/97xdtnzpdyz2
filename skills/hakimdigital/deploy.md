# Deploy, zip, dan catatan teknis

## Deploy (Cloudflare Pages, cara baku sekarang)
Alamat produksi halaman jasa: https://hakimdigital.my.id (Inggris: `/index-en.html`). Portofolio: `<nama>.hakimdigital.my.id`.

1. Satu folder per website berisi `index.html` di akar (dan `img/` bila ada). Ganti dulu link ke alamat baru, di salinan saja.
2. Zip dengan Python (path memakai `/`), bukan `Compress-Archive`. Kode dan langkah dashboard ada di `cloudflare.md`.
3. Website baru: Direct Upload ke project baru lalu pasang custom domain. Website yang sudah ada: redeploy lewat `/deployments/new`.
4. Cek status 200, judul benar, header `server: cloudflare`.

Login dilakukan Hakim lewat Chrome (Claude in Chrome); saya tidak boleh memasukkan kredensial.

## Vercel (cadangan)
Lihat `vercel.md`: kapan boleh dipakai, cara deploy, batasan Hobby (non-komersial), dan cara menghapus project.

## Mengirim zip
Kumpulkan file ke folder, zip dengan Python (path `/`), kirim dengan tool pengiriman file. Cek ukuran dan isinya.

## Catatan teknis Windows
- Di PowerShell, jangan memakai variabel `$T` dan `$t` bersamaan (tidak peka huruf besar, saling menimpa).
- Skrip panjang ditaruh di file `.ps1` dan dijalankan dari sana, bukan dipasang langsung dalam perintah.
- Regex penghapus blok HTML harus berhenti tepat di penutup blok itu. Simpan cadangan sebelum mengubah.

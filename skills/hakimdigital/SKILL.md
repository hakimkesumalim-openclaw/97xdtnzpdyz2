---
name: hakimdigital
description: Skill induk jasa website/landing page Hakim (hakimdigital.my.id) dengan turunan Silver, Gold, Platinum, cara membuat website contoh dari Instagram/Linktree/Canva klien (foto, build, uji, zip), referensi desain, halaman jasa, form order dan Pixel, serta hosting di Cloudflare Pages (utama) atau Vercel (cadangan). Pakai setiap kali Hakim minta membuat website contoh dari Instagram klien, landing page ala hayazushi atau Linktree, mempercantik, mengubah harga atau portofolio, atau men-deploy website, walau tidak menyebut kata "skill".
---

# Hakim Digital (skill induk)

Jasa website dan landing page untuk UMKM dan company oleh Hakim (Instagram @hakimkesumalim). Halaman jasa: **https://hakimdigital.my.id** (Inggris: `/index-en.html`).

File ini adalah pintu masuk. Detail ada di **turunan** di folder yang sama. Baca hanya turunan yang dibutuhkan untuk tugas saat ini.

## Turunan

| Tugas | Baca file |
|---|---|
| Membuat website contoh paket Silver (simple) | `silver.md` |
| Membuat website contoh paket Gold (katalog + WhatsApp/marketplace) | `gold.md` |
| Membuat website contoh paket Platinum (katalog + keranjang ke WhatsApp) | `platinum.md` |
| Langkah teknis Silver/Gold: baca Instagram/Linktree, ambil foto, build 1 HTML, uji, zip | `cara-buat-silver-gold.md` |
| Langkah teknis Platinum: Instagram + Canva, crop foto, build index + katalog + keranjang, uji, zip | `cara-buat-platinum.md` |
| Mencari referensi desain, gaya visual, font | `referensi.md` |
| Mengubah halaman jasa hakimdigital (portofolio, harga, Before/After, fitur) | `halaman-jasa.md` |
| Form order, kode order, Google Spreadsheet, Meta Pixel | `order-pixel.md` |
| Deploy, zip, catatan teknis Windows | `deploy.md` |
| Hosting Cloudflare Pages (cara utama), domain Sumopod, subdomain, redeploy, penampil portofolio, pembersihan VPS | `cloudflare.md` |
| Deploy ke Vercel (cadangan), batasan Hobby, pindah ke Cloudflare, hapus project | `vercel.md` |

Alur membuat website contoh untuk calon klien: `referensi.md` lalu file paket (`silver.md`, `gold.md`, atau `platinum.md`) untuk isi, lalu `cara-buat-silver-gold.md` atau `cara-buat-platinum.md` untuk langkah teknis, lalu `deploy.md` dan `cloudflare.md` (atau `vercel.md` bila diminta). Bila dijadikan portofolio, lanjut `halaman-jasa.md`.

## Paket dan harga (ringkas)

| Paket | Harga | Harga coret | Jenis |
|---|---|---|---|
| Silver | Rp.350.000 | Rp.850.000 | Simple landing page |
| Gold | Rp.750.000 | Rp.1.250.000 | Medium landing page |
| Platinum | Rp.1.250.000 | Rp.1.750.000 | Kompleks landing page |

## Aturan umum (berlaku untuk semua turunan)

- Semua website di portofolio adalah **CONTOH DESAIN** untuk proposal. Calon klien belum deal. Beri label "Contoh Desain" / "Sample Design". Jangan menulis bahwa itu proyek klien yang sudah selesai atau online.
- Hanya pakai data yang diberikan klien. Jangan mengarang sertifikasi, izin, tahun berdiri, jumlah pengikut, atau testimoni.
- Pembayaran 1x termasuk 2x revisi. Harga khusus jasa pembuatan UI, tidak termasuk hosting dan domain. Revisi di kemudian hari dikenai biaya.
- Hosting: utama Cloudflare Pages (gratis, boleh komersial). Vercel hanya cadangan (`vercel.md`); paket gratisnya non-komersial. Jangan menonjolkan nama hosting di teks jualan.
- Mobile first. Uji lebar 375px: `scrollWidth` harus sama dengan lebar layar.
- Satu file HTML statis (CSS dan JS di dalam), gambar di `img/` dikompres (WebP).
- Tombol pesan memakai `https://wa.me/62xxxxxxxxxx?text=...` dengan pesan terisi.
- Data pribadi: halaman publik memuat foto di screenshot Instagram dan ID pixel. Ingatkan Hakim bila ada data sensitif.

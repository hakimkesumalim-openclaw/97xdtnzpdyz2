# Vercel (opsi cadangan)

Cara baku tetap Cloudflare Pages (`cloudflare.md`). Pakai Vercel hanya bila Hakim memintanya atau Cloudflare tidak bisa dipakai.

## Batasan
- Vercel gratis (Hobby) hanya untuk non-komersial. Untuk klien berbayar, iklan, atau halaman tujuan Meta Ads, pilih Cloudflare Pages, atau ingatkan Hakim bahwa Vercel komersial butuh paket Pro.
- Project Vercel lama untuk portofolio dan halaman jasa sudah dihapus (2026-11-18) dan dipindah ke subdomain `*.hakimdigital.my.id`.
- Jangan pakai Netlify (penonton harus login). Link artifact claude.ai juga butuh login, jadi bukan pilihan untuk customer.

## Deploy
- CLI: `npx vercel --prod` dari folder website (berisi `index.html` di akar).
- Alternatif: import dari GitHub, atau Vercel Drop (seret folder ke dashboard).
- Bagikan link production `nama.vercel.app`, bukan link preview.
- Bila penonton diminta login, matikan Vercel Authentication (Deployment Protection) di pengaturan project.
- Login dilakukan Hakim sendiri; jangan memasukkan kredensial.

## Pindah dari Vercel ke Cloudflare
Website Vercel statis bisa diunduh dengan `curl -L` dari alamat produksinya. Vercel memakai URL tanpa `.html` (`/katalog`), jadi simpan sebagai `katalog.html`. Lanjut `cloudflare.md` bagian 1.

## Menghapus project
Hanya atas konfirmasi Hakim; tidak bisa dibatalkan. Sebutkan nama project yang akan dihapus, jangan sentuh project lain. `vercel project rm <nama> --yes` tidak cukup; pakai `vercel project rm <nama> --confirm-name <nama>`, lalu cek dengan `vercel project ls`. Hapus hanya setelah alamat pengganti terbukti jalan, dan ingatkan Hakim mengganti link `*.vercel.app` di bio Instagram, proposal, dan iklan.

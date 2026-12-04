# Cloudflare Pages: hosting, domain, subdomain, redeploy

Dasar keputusan: website statis (satu HTML + gambar) paling cocok di Cloudflare Pages. Gratis, boleh komersial, bandwidth tidak dibatasi, CDN global, tanpa server yang harus dirawat. Vercel gratis (Hobby) hanya untuk non-komersial. VPS hanya untuk yang butuh backend (misalnya admin 3DHY). Untuk halaman tujuan iklan Meta Ads pilih Cloudflare Pages.

## Aturan keselamatan

- VPS 3DHY (toko yang sedang jualan) JANGAN disentuh kecuali Hakim meminta. Pembersihan file di VPS hanya setelah Cloudflare terbukti melayani semua alamat, dan harus dikonfirmasi dulu.
- Project Vercel lama jangan dihapus sebelum semua alamat baru terbukti jalan. Menghapus project Vercel tidak bisa dibatalkan.
- Jangan pernah memasukkan password atau token. Login Cloudflare dan Sumopod dikerjakan lewat Chrome Hakim yang sudah login (Claude in Chrome).
- Mengganti nameserver adalah perubahan yang memengaruhi domain yang sedang tayang. Pastikan record lama tetap ada di Cloudflare dan mode SSL = Full sebelum mengganti.

## 1. Siapkan paket upload (lokal)

Satu folder per website, lalu zip. JANGAN pakai `Compress-Archive` PowerShell: path di dalam zip memakai `\` (`img\foto.png`) sehingga gambar di subfolder 404 setelah deploy. Pakai Python agar path memakai `/`:

```python
import zipfile, os
for name in sorted(d for d in os.listdir('.') if os.path.isdir(d)):
    with zipfile.ZipFile(name + '.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(name):
            for f in files:
                full = os.path.join(root, f)
                z.write(full, os.path.relpath(full, name).replace(os.sep, '/'))
```

Isi zip harus langsung `index.html` di akar, bukan di dalam folder lagi. Ganti dulu link `*.vercel.app` ke alamat baru, di salinan saja, jangan di file asli.

Website Vercel statis bisa diunduh langsung dengan curl dari alamat produksinya. Vercel memakai URL tanpa `.html` (`/katalog`), jadi ambil dengan `curl -L` dan simpan sebagai `katalog.html`. Di Pages, `/katalog` dan `/katalog.html` sama-sama jalan.

## 2. Deploy lewat dashboard (Direct Upload)

Alamat: `https://dash.cloudflare.com/<ACCOUNT_ID>/pages/new/upload` (ACCOUNT_ID ada di URL dashboard setelah login).

Per project:
1. Buka halaman itu, tunggu sampai kolom "Project name" muncul. Dashboard kadang lambat; tunggu 8 sampai 10 detik. Kalau mengetik sebelum halaman siap, kolom tetap kosong dan muncul "Required".
2. Klik kolom nama, ketik nama project, tunggu 2 detik, klik "Create project". Cek bahwa tampil "Your project will be deployed to <nama>.pages.dev".
3. Cari input file lewat `find` ("file input label file"), lalu unggah zip dengan `file_upload`. Jangan klik tombol upload (membuka dialog file yang tidak terlihat).
4. Tunggu tombol "Deploy site" tidak lagi "Loading" (zip besar butuh beberapa detik), klik, lalu tunggu sampai muncul "Continue to project".
5. Kalau salah upload: tombol "Remove all" lalu konfirmasi, lalu upload ulang.

Nama `*.pages.dev` itu unik di seluruh Cloudflare. Kalau nama sudah dipakai orang lain, Cloudflare menambah akhiran acak (contoh nyata: `cka` jadi `cka-dnz`, `helen` jadi `helen-4ut`). Selalu baca alamat sebenarnya di daftar Workers & Pages sebelum memverifikasi.

Verifikasi tiap project: `curl` alamat `.pages.dev`, cek status 200, judul halaman benar, dan gambar di subfolder 200.

## 3. Domain Sumopod ke Cloudflare

1. Tambah domain: `https://dash.cloudflare.com/<ACCOUNT_ID>/add-site` lalu Connect a domain, isi domain, pilih paket Free. Record DNS yang ada ikut tersalin otomatis. Catat dua nameserver yang diberikan.
2. Cek mode SSL di SSL/TLS, harus Full atau Full (strict), jangan Flexible kalau origin (VPS) memaksa HTTPS, karena akan loop redirect.
3. Di Sumopod: Domains, Manage, tab Nameserver, Edit Nameservers, ganti dua isian ke nameserver Cloudflare, Update. Sumopod menampilkan "Nameservers updated successfully".
4. Di Cloudflare, halaman domain, "Check nameservers now". Status "Waiting for your registrar" normal, biasanya 1 sampai 24 jam. Resolver publik dan registry .id bisa lama menampilkan nameserver lama.

Custom domain di Pages tidak bisa dipasang sebelum domain berstatus Active di Cloudflare (Pages menolak dengan "Transfer DNS management"). Jadi urutannya selalu: ganti nameserver, tunggu Active, baru pasang custom domain.

## 4. Custom domain per project (setelah Active)

Sudah diuji (2026-11-18). Alamat per project: `https://dash.cloudflare.com/<ACCOUNT_ID>/pages/view/<nama-project>/domains` (pakai nama project, bukan alamat pages.dev yang berakhiran acak).
1. Tombol "Set up a custom domain", isi domain atau subdomain, Continue, lalu "Activate domain". Cloudflare membuat record CNAME-nya sendiri. Status awal "Initializing" lalu "Verifying", normal.
2. Untuk `hakimdigital.my.id` dan `www`: Cloudflare otomatis menawarkan MENGGANTI record A lama (ke VPS) dengan CNAME ke Pages. Tidak perlu menghapus manual.
3. Hati-hati dashboard lambat memuat (bisa 20 detik). Klik sebelum halaman siap meleset ke tombol "Ask AI" dan membuka panel "Enable Agent Lee access" yang meminta pembuatan token API. JANGAN disetujui, tutup panelnya (tombol X kanan atas). Tinggi layar juga memengaruhi posisi tombol "Activate domain" (kira-kira y=478, atau y=422 bila layar lebih pendek); selalu cek screenshot sebelum klik.
4. Setelah nameserver Active, resolver publik bisa tetap menampilkan nameserver lama berjam-jam. Cek langsung ke Cloudflare: `nslookup <domain> <ns>.ns.cloudflare.com`, lalu `curl --resolve <domain>:443:<ip>`; header `server: cloudflare` berarti sudah dilayani Pages.
3. Pola subdomain: `<nama-instagram-customer>.hakimdigital.my.id` (contoh `cladistributor`), bukan nama paket (bukan `silver.`). Subdomain portofolio (satu per project): `dapoer`, `freshbites`, `cladistributor`, `eono`, `helen`, `cka`, `21nest`, `hayazushi`, `thelinehome` di bawah `hakimdigital.my.id`.
4. Tunggu sertifikat aktif, lalu cek `https://` tiap alamat dengan `curl` (status 200, judul benar, header `server: cloudflare`).

Subdomain yang baru dipasang kadang belum punya DNS beberapa menit (contoh nyata: `freshbites` dan `21nest` baru muncul belakangan walau dashboard sudah "Active"). Cek ulang sebelum panik.

Jebakan DNS di komputer Hakim: provider internet (`dns-cache1.biz.net.id`) menyimpan jawaban "domain tidak ada" berjam-jam, sehingga subdomain baru tampak kosong atau error di browser Hakim padahal sudah normal. Bukti: `nslookup <host> 1.1.1.1` menjawab IP Cloudflare. Solusi: buka lewat data seluler atau Incognito, atau Hakim sendiri mengganti DNS komputer ke 1.1.1.1 dan 8.8.8.8 (jangan ubah pengaturan sistem sendiri). Pengunjung di jaringan lain umumnya tidak terkena.

## 5. Redeploy project yang sudah ada (edit isi situs)

Tidak perlu membuat project baru: buka `https://dash.cloudflare.com/<ACCOUNT_ID>/pages/view/<nama-project>/deployments/new` (Production sudah terpilih), unggah zip baru lewat `file_upload` ke input file (cari lewat `find`; ref bisa bergeser, jangan hafalkan), tunggu tombol "Save and deploy" tidak lagi "Loading" (zip 1 MB lebih bisa 20 detik), klik, tunggu "Success!". Jangan pindah halaman sebelum "Success!". Verifikasi dengan `curl --resolve` dan cari penanda kode baru di HTML. `wait` maksimal 10 detik per panggilan.

Cache: Pages sudah mengirim `Cache-Control: public, max-age=0, must-revalidate` untuk HTML, jadi HTML tidak perlu `_headers`. Untuk `fonts/` dan `img/` pakai `_headers` agar di-cache lama (lihat halaman-jasa.md, bagian Kecepatan). Kalau Hakim melihat versi lama, itu cache browsernya sendiri (Incognito atau Ctrl+Shift+R).

## 6. Pelajaran dari penampil portofolio (halaman hakimdigital)

Kartu portofolio membuka penampil iframe dengan tombol Desktop | HP. Aturan agar tampil benar, terutama di HP:
- Mode Desktop: iframe dibuat lebar tetap 1280 px lalu di-`scale` agar pas lebar bingkai (hitung ulang saat buka, ganti mode, dan resize). Jangan biarkan iframe selebar layar HP, hasilnya jadi tampilan mobile.
- Mode HP: bingkai `box-sizing:border-box; width:min(390px,100%)` dengan border tipis di layar kecil, supaya tidak terpotong.
- Tombol tutup memakai entitas `&#10005;`. Menulis simbol langsung lewat tool bisa rusak jadi `âœ•` (mojibake). Cek `grep 'âœ'` setelah mengedit.
- Link keluar (WhatsApp, Google Maps) tidak bisa tampil di dalam iframe (ditolak). Di tiap situs contoh, sisipkan skrip sebelum `</body>` yang, hanya bila `window.top!==window`, memberi `target="_blank"` pada link lintas-origin (abaikan `#`, `tel:`, `mailto:`, `javascript:`). Jangan pakai `<base target>`, karena link `#section` ikut membuka tab baru.
- Halaman Pages tanpa `404.html` mengembalikan `index.html` untuk path yang tidak ada, jadi `/katalog` yang "200" belum tentu ada. Bandingkan ukuran dengan halaman utama, dan cek ke situs asli mana yang memang punya halaman kedua (hanya thelinehome yang punya `katalog.html`).

## 7. Setelah semua terbukti jalan (urutan yang sudah dikerjakan)

1. Bersihkan file hakimdigital di VPS atas konfirmasi: periksa dulu dengan `ls`/`grep -l hakimdigital`, hapus symlink `sites-enabled` dan file `sites-available` (`hakimdigital`, `hakimdigital-demo`), `nginx -t` lalu reload, `certbot delete --cert-name hakimdigital.my.id`, hapus `/srv/hakimdigital*`. File dan sertifikat 3DHY tidak disentuh; cek 3DHY tetap 200 sesudahnya.
2. Hapus project Vercel lama hanya atas konfirmasi Hakim (tidak bisa dibatalkan, sebutkan nama-namanya, dan project lain di akun jangan disentuh). `vercel project rm <nama> --yes` TIDAK cukup; CLI menolak dan minta persetujuan. Setelah Hakim menyetujui jalankan `vercel project rm <nama> --confirm-name <nama>`. Cek lagi dengan `vercel project ls`.
3. Ingatkan Hakim mengganti link `*.vercel.app` lama di bio Instagram, proposal, dan iklan ke subdomain baru, karena link lama kini mati.
4. Isi `index.html` halaman utama memakai link subdomain baru, bukan `vercel.app`.

## Tips Claude in Chrome

- Panggil `tabs_context_mcp` lebih dulu, buka tab baru, dan tutup tab setelah selesai.
- Dashboard Cloudflare dan Sumopod sering lambat. Pakai `wait` lalu `screenshot` untuk memastikan halaman siap sebelum mengetik.
- Prefer `browser_batch` untuk rangkaian klik yang sudah pasti.
- Klik via `ref` (dari `find`) lebih andal daripada koordinat saat tombol berubah posisi.

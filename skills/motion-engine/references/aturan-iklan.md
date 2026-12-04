# Ringkasan IKLAN.md (aturan iklan motion-engine)

Ringkasan angka-angka kunci. Sumber lengkap + bukti ukur: `$ME/IKLAN.md`. Tiap aturan lahir dari kesalahan nyata; bila menambah aturan, tulis sebabnya.

## 1. Musik
- **`rencana` (composition_plan), bukan `prompt`.** Bagian per scene, patok ke perubahan SUASANA (gelap/terang/puncak), bukan tiap beat: tiap batas bagian = tempat generator membuat breakdown (16 bagian → 24 dtk lubang; 8 bagian + negative_styles `breakdown, silence, quiet intro, fade in, sparse` → tanpa lubang). Batas API: 3–120 dtk/bagian, maks 30 bagian, 3 dtk–10 mnt total. `force_instrumental` ditolak bersama plan (422): instrumental dari `text` berisi label saja + `vocals` di negative_styles.
- **Jangan minta "sparse/quiet/patient/no melody yet/hampir senyap"** → jadi senyap. Minta "tense but always present", "steady and continuous", "insistent repeating motif". Suasana gelap diurus AMPLOP (bisa menurunkan bed, tak bisa menghidupkan bed yang tak ada).
- **Sekali tukikan sengaja** (≈ -14 → -23 → -13 dB, hening 0,4 dtk) tepat sebelum hentakan terbesar; selain itu amplop tak boleh menukik >6 dB dalam 1,5 dtk (terdengar bolong). Mixer memperingatkan; untuk titik ini diharapkan.
- **Minta trek lebih panjang + bagian `[tail]` buangan** (atau `detik: ({total}) => total + 10`): generator menaruh outro/fade di ujung. Video 30 dtk → minta 40.
- **Bed pendek (≤6 dtk) tetap pakai `rencana`** (2 bagian: `[intro]` 3 dtk "from the very first beat, steady, always present" + `[tail]`), kalau tidak intro memakan 25% video → lubang.
- **Intro "denyut sub" = lubang** (pulsa <70 Hz dibuang HPF). Denyut itu tugas SFX (`bass-duk`); musik minta pad yang selalu ada.
- **Musik boleh berhenti** (mis. blank 3 dtk): pakai DUA trek (bgm berhenti, bgm-d mulai), bukan bagian "senyap". `check` tetap melapor bolong; sebut angka + sebab.
- **Ukur trek dulu** (`volumedetect` per 3 dtk) sebelum menulis amplop. Amplop mengompensasi, bukan menambah arc ke-2 (ayunan >20 dB). Intro 9–10 dB di bawah groove = lubang → amplop Hook +6 dB.
- **Generator tak menepati batas bagian** (drop meleset 2,7 dtk; groove masuk 3 dtk telat). Ukur letak drop (volumedetect 0,5 dtk, atau pita >5 kHz untuk chiptune), sambung di ketukan, kompensasi dengan amplop/`tata.ekor`; `luar: true` mencegah `motion music` menimpa trek hasil sunting. Trek luar (Suno): ukur tempo via autokorelasi onset, sambung kelipatan 8 bar.
- **Kick tidak boleh memimpin**: musik <120 Hz tak boleh lebih keras dari pita bicara VO (check menggagalkan). negative_styles selalu: `heavy four-on-the-floor kick`, `booming sub bass`, `trap 808`. Tenaga dari arpeggio/hi-hat/tepuk (di atas pita bicara).
- **A cappella (tanpa alat)**: minta via rencana + daftar `hindari` alat lengkap; buktikan dengan lonjakan >12 dB/50 ms per menit (60–200 Hz & 2–8 kHz; nasyid ≈0,6–1,6 vs berinstrumen 72–224). Bed a cappella SELALU dilaporkan bolong (jeda napas); jelaskan, jangan tambal dengan kompresor. Paduan suara pria di bawah VO bariton: bed mulai -20 dB, `gainVO` 1,95, th 0,02 ratio 10.
- Dua suara dalam satu video: `voice` per baris `vo`; ukur kedua kecepatan (selisih 2 kar/dtk cukup bikin baris bocor).
- Whoosh transisi: "very soft gentle airy swish, muted, no harsh high frequencies", gain 0,12. Hentakan isi (stempel, klik) tetap keras.
- Kuis cepat/hitungan/daftar pendek = SATU baris VO, jadwal kartu dari timestamp kata (bukan 15 baris pendek).

## 2. SFX / mix
- Hentakan besar dilapis 4 (riser-long −1,3 · whoosh-rev −0,2 · impact-hit 0 · sub-drop +0,02), hanya sekali per video. Iklan 30 dtk ≈ 48 cue, 45 dtk ≈ 54; gambar yang menghentak tanpa bunyi terbaca lambat.
- `duckMusik` default mesin `th 0.02 · ratio 8`; config yang lebih lemah (th 0,12 ratio 3) mematikan ducking tanpa ada yang sadar. **Yang menentukan kedalaman adalah threshold, bukan ratio.** Duck dalam memotong dB yang sama di mana pun; bagian padat perlu amplop lebih rendah, bagian tipis jangan di-duck lebih.
- "VO nggak kedengeran" → ubah TIGA sekaligus: bed −2…−4,4 dB, duck th 0,03 ratio 8, `gainVO` 1,45→1,75 (terburuk −0,2 → +8,1 dB). **Ukur per jendela baris** di 300 Hz–4 kHz, bukan rata-rata berkas. Suara tipis (mis. 13,8 kar/dtk) mulai bed −20 dB. Klip testimoni/obrolan: musik ≥ +12 dB di bawahnya.
- Transien pendek menurunkan RMS: naikkan `gainSFX` (0,80→0,95) dan percayai A/B bus, bukan rata-rata.
- Motif nada: SATU berkas + `nada` (semitone, mis. 0/−3/+5), bukan tiga generate. Pakai `nada` juga untuk memisahkan dua bunyi kembar (selisih 1).
- Titik A/B bus SFX harus jatuh di celah VO (di tengah VO selisihnya 0,0 dB walau bus sehat).
- Puncak audio: yang divalidasi bukan yang dikirim (ffmpeg 6.1 −1,3 vs 8.1 +0,7 dBTP pada master identik). Koreksi pakai limiter, bukan gain; render mengukur encode AAC di mesin render; `check` memutuskan pada angka MP4 (target −14 LUFS, −1,0 dBTP, margin 0,3).

## 3. Voice-over
- Setelan teruji (Rama Digital): style 0,72 · stability 0,14 · speed 1,20 (batas API; 1,22 ditolak). Satu merek = satu suara. v4 mengabaikan `style`.
- Naskah ditulis untuk intonasi: kalimat pendek, tanda baca = perintah nada. **v4 berhenti ±0,8 dtk di tiap titik/tanda tanya → pakai koma di tengah baris, titik hanya di ujung.**
- Hitung kebutuhan per scene: `off + Σ(kar/kar-per-dtk) + (n−1)×jeda + ekor`. Potong kalimat yang membacakan ulang teks layar, bukan angkanya. Jangan bacakan ulang teks layar.
- Audio tag v4 tak terbaca & +0,3–0,9 dtk/baris; baris yang dipaku ke hentakan jangan pakai tag penambah bunyi (`[sighs]` +0,65 dtk). Kapsi ditulis tanpa tag.
- `dengar: /kata-tersulit/i` (+`coba` default 4; ±Rp150/take). Nama dua kata merek bisa tak pernah lolos STT → dengarkan sendiri.
- Ejaan teruji: `C T W A` ✓ (jangan "Ce Te We A"); `ctwa_clid`→`C T W A C L Ai Di`; `TOF/MOF/BOF`→`T O F` dst; `audience`→`odiens`; `WhatsApp`→`wasap`; `landing`→`lending`; `build`→`bilt`; `AI`→`ei-ai` (bukan `ei ai`); `CRM` dibiarkan; `AIClub`→`ei-ai klab`; `Excel`→`Eksel`; `Chat Wulan`→`Chat Mbak Wulan` via `lafal`; `Claude`→`Klo'd` (3/3, tapi STT tak stabil); `Repliz`→`Replis` (di tengah kalimat); `bug` dibiarkan + `dengar`. Ejaan ber-spasi (`si er em`) membuat TTS berhenti sesudahnya. Titik dalam domain dibaca "dot" (otomatis di `ucapkan()`). **Uji ejaan dengan konteks sebelum/sesudah produksi.**
- Sunyi total yang disengaja terdengar sebagai kesalahan teknis; ganti dengan tukikan musik −9 dB 0,45 dtk + SFX tetap bunyi.
- Rekaman (`klip`/`rekaman`): potong per sampel, jangan pangkas senyap awal, WAV bukan MP3; shot dalam kelipatan 0,05 dtk; komposisi `<video>` mengisi `window.__omSiap` dengan janji seek. Footage TikTok/WA: isolasi suara dulu (ElevenLabs `/v1/audio-isolation`), tutup tulisan/logo sumber dengan pita OPAK penuh di dalam pembungkus video.

## 4. Cerita
- PAS: Problem spesifik (beri angka: "47 kali bulan ini") → Agitate dengan akibat BISNIS → Solution ditunjukkan sebagai pekerjaan selesai, bukan brosur.
- 3 detik pertama = saringan ("Era agentic udah mati." bukan "Halo, kenalin kami…"). Patokan hook rate: Meta <15% lemah, 20–25% rata-rata, ≥30% kuat; TikTok <18% lemah, ≥40% kuat.
- CTA: kata kerja di depan + alasan; VO sama persis dengan tulisan tombol.
- Panjang: titik manis feed 6–15 dtk; tawaran high-ticket boleh 45 dtk; jangan 45 dtk untuk tawaran 15 dtk.

## 5. Gambar / gerak
- Frame 0 = sampul: ukur rasio simpangan baku luma frame 0 / median detik pertama (<0,75 gagal). Penyebab umum: fade loop di DUA ujung → hanya ujung belakang. Slab kapsi yang muncul belakangan juga menggagalkan → paku kapsi pertama di 0,00 tanpa fade (`off: 0.15`, `active.at <= 0.001 ? 1 : …`); kapsi tak boleh mengulang teks yang sudah besar. Jangan bekukan frame pembuka. Sampul kustom `sampul.detik` pada detik hentakan pertama mendarat.
- Ikon produk = SVG sederhana yang dikenali, bukan berkas merek.
- Gambar AI: keluar ≈1024×1536/2 MB → perkecil ke 2× kotak, atau tab Chromium mati tanpa galat jelas. Jalur: `/responses` + tool `image_generation` (slot `model` = driver teks utama gateway; `background: transparent` ditolak → foto putih di dalam kartu putih). Dengan referensi, hasil mengikuti RASIO REFERENSI, potong referensi ke rasio target. Satu klausa gaya + satu merek fiktif untuk seluruh set; tokoh sama → kirim gambar pertama sebagai `input_image`. Klausa produk hanya untuk gambar produk itu; tulis ejaan label per gambar, jangan beri contoh nilai di klausa bersama. Potong latar: `rembg birefnet-general-lite`, satu proses per foto, `MemoryMax=8G`.
- Gerak = kosakata: kata masuk satu per satu dari KANAN (dari kiri menabrak: "diiklanmu"), entrance `easeOutBack`, tiap scene masuk dari sumbu berbeda, kamera tak parkir, isi keluar sebelum potongan, CTA bernapas sampai frame terakhir. Kilat hentakan RADIAL (jatuh transparan di 70%), bukan screen blend rata.
- Watermark preview: satu baris 21 px di `bottom: 18`, putih 0,5 alpha di scrim; dipasang di komposisi, bukan ffmpeg.
- Recap footage mentah: satu `<video>` per shot, `src` hanya shot aktif + berikutnya (kalau tidak, 2–6 frame kosong di awal tiap tab); HLG → `zscale`+`tonemap=hable`; periksa rotasi lewat contact sheet. Uji `motion render --frames=60`.
- Demo share-screen: crop ke panel perlu, BUANG rentang yang menampilkan kontak/chat/email/token.

## 6. Jebakan mesin
`apply` memulihkan `.jsx` dari `.asli` (sunting keduanya) · akar `React.Fragment` + `hint-size="100%,100%"` (bukan pembungkus `aspectRatio`) · cache aset dikunci `.kunci` (naskah/parameter berubah → regenerate sendiri) · `asetpts` sesudah tiap `amix` · bus VO/musik kosong sah (`aevalsrc=0`) · `check` melewati cek VO bila tanpa VO.

## 7. Rasio
9:16, 4:5, 1:1 sama-sama lebar 1080 → metrik mendatar identik.
```js
const TINGGI = H >= W * 1.5;                              // 9:16 = layout asli
const K = TINGGI ? 1 : Math.min(1, (H / 1920) * 1.25);    // 4:5→0,88 · 1:1→0,70
const f = (n) => Math.round(n * K);                       // huruf, jarak, padding
const V = (frac, abs) => (TINGGI ? abs : Math.round(H * frac));
```
Natif tegak: padatkan JARAK antar-blok (buang ruang kosong dulu), jangan perkecil kanvas. Objek utuh (mockup, nisan, panel) diskala utuh dengan `f()`. Titik berpasangan (chip+kabel SVG) diturunkan dari variabel yang sama. Natif 16:9 penuh teks → DUA layout (landscape + satu tegak untuk tiga rasio). Komposisi tegak jangan 16:9 (anggaran terbatas: 9:16, 4:5, 1:1).

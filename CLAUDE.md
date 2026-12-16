# AI & PjBL di Kelas — Slide ToT Guru (Slidev)

Presentasi Aidil Saputra Kirsan sebagai narasumber **Sesi 2 (Pengenalan AI), Sesi 3 (Pengenalan PjBL),
Hands-on, dan Presentasi hasil** pada Pelatihan Guru & Tenaga Kependidikan (ToT).
Jawab dalam Bahasa Indonesia, santai tapi jelas.

- **Acara:** Kamis, 17 Desember 2026 (poster rundown tertulis "Rabu, 16 Des" dan ada salah ketik jam —
  user: acaranya Kamis, jam di poster hanya typo). Tempat: SMA Katolik A. Adisutjipto,
  Jl. MT Haryono No. 32/35, Batu Ampar, Balikpapan Utara. Sambutan GM Witel (Telkom).
- **Jadwal (WITA, update rundown Day 2):** Sesi 1 Psikologi Anak (narasumber lain) 08.30–09.00 · Q&A 09.00–09.30 ·
  **Sesi 2 AI 09.30–10.00 (30 mnt)** · **Sesi 3 PjBL 10.00–10.15 (15 mnt)** · Hands-on 10.15–11.15 · Presentasi, feedback, refleksi 11.15–12.00 · Penutup 12.00–12.05.
- **Peserta:** mayoritas guru SMA, sedikit guru SMP. Sudah cukup terbiasa memakai layanan AI (chatbot).
- **Keputusan alat:** hands-on peserta memakai alat berbasis browser (Gemini Canvas / Claude Artifacts / ChatGPT Canvas);
  Claude Code / Antigravity / Codex hanya DEMO oleh narasumber (instalasi + umumnya berbayar).

## Versi ramping (jadwal baru)
Sesi 2 = 30 mnt, Sesi 3 = 15 mnt → slide SimpleQA, demo agen, GuruPintar, "yang bergeser", tujuh elemen, jejak belajar, kurikulum diberi `hide: true` (tidak dihapus). Poin intinya ada di catatan pembicara slide pembuka Sesi 3. Nomor slide di tabel komponen = nomor sebelum disembunyikan.

## Benang merah
> AI membuat jawaban jadi murah. Yang tetap mahal adalah proses berpikir dan karya nyata —
> karena itu PjBL makin penting, dan guru bisa memakai AI untuk merancangnya.

Alur: peta hari → profil → polling → penebak kata (TebakKata) → SimpleQA (analogi ujian pilihan ganda) →
**tangga pemakaian AI** (bertanya / konteks / membuat / mendelegasikan) → resep prompt → demo Canvas → demo agen →
data pribadi siswa (UU PDP) → GuruPintar (aturan tertulis + tercatat) → pertanyaan jembatan ke Sesi 2 →
**Sesi 3**: jawaban → tugas yang bergeser → **7 elemen Gold Standard PBL** → **6 sintaks PjBL × peran AI** →
**skala AI (AIAS)** → contoh proyek lokal → jejak belajar → kurikulum → **praktik 4 langkah** (prompt) →
kalau macet → presentasi (Suka/Tanya/Usul) → penutup → sumber.

## Jalankan
```bash
npm install            # node_modules disalin (clone APFS) dari asli-atau-hoaks
npm run dev            # http://localhost:3030 · presenter: /presenter
npm run build
npm run export         # PDF
```
Node 22 lewat mise (`.nvmrc`). Slidev v53. Deploy GitHub Pages lewat `.github/workflows/deploy.yml` (base = nama repo).
User commit & push sendiri.

## Desain: versi TERANG dari konsep SIMFONI (sama dengan asli-atau-hoaks)
User menolak tampilan "AI slop" dan gaya gelap untuk deck ini. Setiap ide inti = diagram yang bercerita per klik,
BUKAN grid kartu/badge/emoji/gradien. Label = mono huruf kecil (`.label-kolom`). Statement slide = `layout: center` + `class: malam`.
Token `:root` di styles/index.css: latar `#f6f7f9`, teks `#10131a`, redup `#4a5160`, garis `#e1e4ea`, biru `#1f62d6`
(bagian kunci judul), teal `#0b7a6e` (aksen/nomor), merah `#c0392b` (peringatan).
Font (dipilih user Des 2026): judul **Instrument Serif** 54px (bagian `.biru` miring/italic), isi **Instrument Sans**, label/angka **DM Mono**.
Judul = kalimat pernyataan dua warna; `v-mark` maks 1/slide; setiap angka luar wajib `.sumber`.
Komponen klik: `useSlideContext().$clicks` + frontmatter `clicks: N`; mode ekspor menampilkan daftar ringkas.
- Header (`global-top.vue`): judul · penanda 4 sesi (dibaca dari awalan `bagian`: Sesi 2 / Sesi 3 / Praktik /
  Presentasi|Penutup) · nama bagian + ikon 3D sesi (computer / puzzle / tool / megaphone; lainnya notebook / file-text).
- Ilustrasi hidup: `<Benda3D nama gerak>` = objek 3D `public/3d/<nama>.png` dari **3dicons.co gaya "premium"**
  (hitam doff + emas, CC0; URL: `https://3dicons.sgp1.cdn.digitaloceanspaces.com/v1/dynamic/premium/<nama>-dynamic-premium.png`).
  User MENOLAK aset mirip emoji (Noto/Fluent/Lottie emoji sudah dibuang). Gerak: muncul saat slide dibuka, lalu
  `melayang` / `berayun` / `putar`. Maksimal 1 objek per slide isi (sampul boleh beberapa).
- Maskot: robot putih bergaya 3D dari LottieFiles (Lottie Simple License, dipilih user Des 2026) lewat `<RobotAI pose>`;
  roda gigi robot-kerja diwarnai ulang ke teal. Robot menggantikan objek 3dicons di slide yang memakainya (tetap 1 objek/slide).
- Transisi slide: `transition: geser | geser-balik` (headmatter; CSS di styles/index.css) = geser halus kiri/kanan + isi slide muncul bertahap. Header/footer diam.
- Slide 9: klik 1 → video diganti simulasi hidup `public/sim/parabola.html` (iframe, offline; buatan sendiri, BUKAN hasil Gemini — bisa diganti kode unduhan Canvas). Ekspor = poster video.
- Slide Langkah 1–4 (`class: vt`, `transition: view-transition`): judul, kotak prompt & timer "bergerak" antar slide.
- Teks slide dibuat SINGKAT (user minta dipersingkat): detail pindah ke catatan pembicara.
- `.prompt` = templat perintah, digambar seperti kotak ketik chat (label "pesan ke AI" + tombol kirim).
  User menolak gaya kartu ber-border-kiri tebal (dianggap "AI slop"). Di slides.md, baris dipisah `<br>` dan indentasi `&nbsp;`
  (Vue memadatkan spasi; baris kosong memutus blok HTML markdown — jangan pakai `<pre>`).

## Komponen
| File | Slide | Isi |
|---|---|---|
| `SampulJalur.vue` | sampul | jalur naik: bertanya → merancang → membuat → dipamerkan |
| `TebakKata.vue` | 5 | penebak kata, contoh "PjBL menaikkan nilai 23%" (ILUSTRASI) (`clicks: 3`) |
| `TahuTidakTahu.vue` | 6 | SimpleQA o4-mini vs gpt-5-thinking-mini (versi terang) |
| `TanggaAI.vue` | 7 | 4 anak tangga + penanda "kebanyakan kita di sini" (`clicks: 5`) |
| `RodaPjBL.vue` | 16 | 7 elemen Gold Standard PBL + "di era AI" (`clicks: 8`) |
| `AlurPjBL.vue` | 17 | 6 sintaks PjBL, peran AI guru vs siswa + "tetap manusia" (`clicks: 7`) |
| `SkalaAI.vue` | 18 | AI Assessment Scale 1–5 + pemetaan per tahap proyek (`clicks: 6`) |
| `JadwalPraktik.vue` | 23 | garis waktu hands-on 10.15–11.15 |
| `Benda3D.vue` | banyak | objek 3D: animasi masuk tiap slide dibuka + gerak terus-menerus; ekspor = diam |
| `RobotAI.vue` | 4, 13, 22, 28, 30 | maskot robot 3D Lottie (`public/lottie/robot-<pose>.json`: halo/pikir/kerja/macet); main hanya saat slide aktif, ekspor = frame diam |
| `HitungMundur.vue` | 24–27, 29 | hitung mundur per langkah (10/10/10/20 mnt) & presentasi 3 mnt; klik angka = mulai/jeda |
| `PollingHidup.vue` | 4 | polling hidup: QR → `public/polling/` (HP) → ntfy.sh topik di `components/polling.config.js` (juga tertulis di polling/index.html) → batang di slide via SSE; satu suara/HP; tombol "kosongkan" |
| `Tangkapan.vue` | 12 | video/gambar GuruPintar (dari SIMFONI, warna terang) |

## Data & sumber (jangan mengarang angka baru)
| Data | Sumber | Catatan |
|---|---|---|
| SimpleQA 24/75 vs 22/26 | OpenAI, "Why language models hallucinate" (Sep 2025) | sama dengan SIMFONI |
| 7 elemen | PBLWorks, Gold Standard PBL | |
| Skala AI 5 tingkat | Perkins, Furze, Roe & MacVaugh (2024), JUTLP 21(6) | nama diadaptasi ke B. Indonesia |
| Sintaks PjBL 6 langkah | panduan Kemendikbud | |
| Pembelajaran mendalam, kokurikuler, mapel pilihan KKA | Permendikdasmen No. 13/2025 | **VERIFIKASI sebelum tampil** |
| UU PDP | UU No. 27/2022 | |
| GuruPintar 170 permintaan / 315.382 token | panel admin, 11 Nov 2026 | dari SIMFONI; agregat |

## Belum selesai (TODO)
- Slide 9: `public/demo-canvas.mp4` SUDAH ADA (rekaman asli Gemini Canvas, 29 dtk, 1280×578) + poster `demo-canvas.jpg`.
  Prompt perekamannya di `PROMPT-REKAMAN.md`. Slide 10: `public/demo-agen.mp4` terpasang (Antigravity, 117 dtk) tetapi baru sampai agen mulai bekerja; hasil aplikasi belum terekam.
- Lembar praktik SUDAH jadi halaman: `public/praktik/index.html` → https://myst-tech.com/presentasi-PJBL-AI/praktik/ (QR `public/qr-praktik.svg` di slide 23). Ubah isi prompt di sini DAN di LEMBAR-PRAKTIK.md + slide 24–28.
- Verifikasi regulasi kurikulum (slide 21) & status gratis/berbayar alat AI.
- Konfirmasi: jumlah peserta & kelompok, ketersediaan Wi-Fi/laptop, apakah guru punya akun belajar.id.

## Privasi
Jangan memuat data siswa/guru asli. Tangkapan GuruPintar hanya tab Prompt AI (tanpa email akun).

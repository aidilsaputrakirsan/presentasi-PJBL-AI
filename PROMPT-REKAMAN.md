# Prompt rekaman cadangan demo — slide 9 (Gemini Canvas)

Target file: `public/demo-canvas.mp4` (+ opsional `public/demo-canvas.jpg` sebagai poster/ekspor PDF).
Slide 9 otomatis memutar video ini (tanpa suara, berulang) begitu file ada.

Persiapan sebelum menjalankan prompt:
- Buka Chrome, login ke gemini.google.com dengan akun yang **aman ditampilkan** (bukan akun yang memperlihatkan
  email pribadi/siswa). Ukuran jendela ±1280×800, zoom 100%.
- Tutup tab lain dan notifikasi.

---

## Prompt untuk Claude in Chrome

```
Tolong rekam satu demo singkat di tab ini untuk dipakai sebagai video cadangan presentasi.
Aktifkan perekaman sejak langkah 1 sampai selesai, dan beri jeda ±1,5 detik setelah
setiap langkah penting supaya penonton sempat melihat.

1. Buka https://gemini.google.com/ dan mulai chat baru.
2. Aktifkan Canvas (lewat tombol "Canvas" atau menu alat di kotak ketik).
3. Ketik prompt berikut di kotak chat (jangan ditempel sekaligus kalau bisa diketik,
   supaya terlihat seperti guru mengetik), lalu kirim:

   Buatkan simulasi gerak parabola untuk siswa kelas X. Siswa bisa menggeser sudut
   lempar (0–90 derajat) dan kecepatan awal (5–30 m/s), lalu lintasannya tergambar
   beserta jarak terjauh dan tinggi maksimum. Bahasa Indonesia, tampilan sederhana,
   bisa dibuka di HP.

4. Tunggu sampai Canvas selesai membuat dan pratinjau simulasinya tampil.
   Kalau muncul pilihan antara kode dan pratinjau, pilih pratinjau.
5. Di pratinjau, geser slider sudut ke sekitar 30°, lalu 45°, lalu 60°.
   Lalu ubah kecepatan dari nilai awal ke sekitar 25 m/s. Tunggu lintasannya berubah setiap kali.
6. Kirim pesan lanjutan:  Angkanya terlalu kecil di HP, perbesar.
7. Tunggu pratinjau diperbarui, lalu geser slider sudut sekali lagi.
8. Hentikan perekaman dan simpan hasilnya dengan nama demo-canvas.

Batasan:
- Jangan klik Share/Publish, jangan membuka menu profil atau pengaturan akun.
- Jangan membuka tab atau situs lain.
- Kalau Gemini menampilkan error atau Canvas tidak tersedia, berhenti dan beri tahu saya
  (jangan mencari jalan lain).
- Durasi ideal 40–70 detik.
```

---

## Setelah dapat filenya

- **Kalau hasilnya MP4:** salin ke `public/demo-canvas.mp4`.
- **Kalau hasilnya GIF** (perekam Claude in Chrome biasanya GIF): taruh sebagai `public/demo-canvas.gif`,
  nanti slide 9 disesuaikan (GIF bisa langsung diputar tanpa konversi).
- **Alternatif rekam layar sendiri:** saat Claude in Chrome menjalankan langkah di atas (tanpa langkah rekam),
  tekan `Cmd + Shift + 5` → rekam bagian jendela Chrome → hasil `.mov`, lalu ubah ke MP4:
  ```bash
  avconvert --source ~/Desktop/rekaman.mov --output public/demo-canvas.mp4 --preset Preset1280x720
  ```
  (`avconvert` bawaan macOS, tidak perlu ffmpeg.) File `.mov` sudah di-gitignore.
- Poster `demo-canvas.jpg` (untuk PDF) bisa diambil dari satu frame video dengan Playwright.
- Periksa sebelum dipakai: tidak ada email/nama akun yang terbaca di rekaman.

---
---

# Prompt rekaman cadangan demo — slide 10 (agen AI)

Target file: `public/demo-agen.mp4` (+ `public/demo-agen.jpg` sebagai poster/PDF).

**Beda dengan slide 9:** agen (Claude Code / Codex / Antigravity) bekerja di **terminal/editor**, bukan di tab
Chrome, jadi Claude in Chrome tidak bisa merekamnya. Rekam layar sendiri dengan `Cmd + Shift + 5`.
Isi yang perlu terlihat di video, sesuai poin di slide: **perintah bahasa Indonesia → agen membuat rencana →
menulis beberapa berkas → menjalankan & memeriksa sendiri → memperbaiki → aplikasinya dibuka di browser.**

## Persiapan (±5 menit)

1. Buat folder kosong khusus demo (jangan di dalam project lain):
   ```bash
   mkdir -p ~/Projects/demo-kuis-kelas && cd ~/Projects/demo-kuis-kelas
   ```
2. Terminal: perbesar huruf (`Cmd +` 2–3 kali, ±18 pt) dan pakai tema terang kalau ada, supaya terbaca di proyektor.
   Ukuran jendela ±1280×720. Matikan notifikasi (Focus / Jangan Ganggu).
3. Jalankan `claude` di folder itu. **Cek layar sambutan:** kalau menampilkan email akun, rekam mulai
   *setelah* layar itu tertutup (atau ketik `/clear` dulu).
4. Supaya video tidak terhenti oleh dialog izin, izinkan agen menyunting berkas di folder demo ini
   (pilih "Yes, and don't ask again" untuk edit, atau tekan `Shift+Tab` ke mode auto-accept edits).
   Perintah terminal tetap boleh dikonfirmasi; itu justru memperlihatkan bahwa guru tetap memegang kendali.

## Prompt untuk agen (ketik, jangan tempel, supaya terlihat seperti guru mengetik)

```
Buat aplikasi web kuis kelas sederhana untuk siswa SMA, Bahasa Indonesia.

- Guru menulis 5 soal pilihan ganda (soal, 4 pilihan, kunci) di satu halaman.
- Siswa membuka halaman kuis dari HP, mengisi nama panggilan, lalu menjawab satu per satu.
- Setelah selesai, muncul papan skor berurutan dari nilai tertinggi.
- Simpan data di browser saja (localStorage), tanpa server dan tanpa login.
- Isi dengan 5 contoh soal Fisika kelas X tentang gerak lurus.
- Tampilan sederhana, huruf besar, nyaman di layar HP.

Sebelum menulis kode, tulis dulu rencanamu dalam 4–5 poin singkat.
Setelah selesai, buat dan jalankan pemeriksaan otomatis kecil untuk menghitung skor,
perbaiki sendiri kalau ada yang gagal, lalu buka index.html di browser.
```

Tunggu sampai agen selesai (umumnya 2–5 menit). Setelah aplikasinya terbuka di browser, lanjutkan:

```
Tombol pilihan jawabannya terlalu kecil di HP. Perbesar dan beri warna hijau/merah
setelah siswa menjawab.
```

## Yang dilakukan saat merekam

1. `Cmd + Shift + 5` → **Rekam Seluruh Layar** (agen akan berpindah dari terminal ke browser).
2. Ketik prompt pertama, kirim. Biarkan agen bekerja; **jangan menggulir** terlalu cepat supaya rencana,
   daftar berkas yang dibuat, dan hasil pemeriksaan (✓ / error lalu diperbaiki) terlihat.
3. Saat browser terbuka: isi nama "Demo", jawab 2–3 soal (sengaja salah satu), lihat papan skor.
4. Kirim prompt lanjutan, tunggu, muat ulang browser, jawab satu soal lagi.
5. Hentikan rekaman (ikon ⏹ di menu bar).

Durasi mentah biasanya 3–6 menit. Tidak masalah: potong bagian menunggu yang terlalu lama di QuickTime
(`Cmd + T` untuk memangkas awal/akhir, atau rekam ulang per bagian). Video di slide diputar tanpa suara dan
berulang, lalu dinarasikan secara lisan.

## Setelah dapat filenya

```bash
avconvert --source ~/Desktop/<nama-rekaman>.mov --output public/demo-agen.mp4 --preset Preset1280x720
```

Lalu beri tahu saya. Slide 10 akan saya ganti dari kotak putus-putus ke pemutar video (seperti slide 9),
dan saya ambil satu frame untuk `demo-agen.jpg`.

**Periksa sebelum dipakai:** email akun di layar sambutan Claude Code, nama pengguna/jalur folder di prompt
terminal, tab browser lain, notifikasi yang muncul.

## Kalau memakai alat lain

- **Codex CLI:** jalankan `codex` di folder demo, prompt sama persis.
- **Antigravity:** buka folder demo sebagai workspace, tempel prompt di panel Agent. Antigravity bisa
  membuka browser sendiri untuk menguji, jadi bagian "buka index.html" terlihat lebih jelas.

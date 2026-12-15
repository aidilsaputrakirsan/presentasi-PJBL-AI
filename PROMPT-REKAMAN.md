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

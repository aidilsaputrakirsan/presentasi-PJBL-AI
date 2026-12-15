# Lembar Praktik — Merancang Proyek PjBL Bersama AI

Pelatihan Guru & Tenaga Kependidikan (ToT) · SMA Katolik A. Adisutjipto, Balikpapan · Kamis, 17 Desember 2026
Narasumber: Aidil Saputra Kirsan (Institut Teknologi Kalimantan)

**Yang dikumpulkan pukul 12.30:** rancangan proyek satu halaman (Google Docs kelompok) + tautan media interaktif.
**Presentasi pukul 13.15:** 3 menit per kelompok.

Buka **gemini.google.com** (pilih *Canvas*) atau **claude.ai**, masuk dengan akun Google.
Salin perintah di bawah, ganti bagian `[dalam kurung siku]`.

> Jangan memasukkan data pribadi siswa (nama + nilai, NIK/NISN, alamat, foto wajah, catatan BK).
> Pakai "Siswa A", nomor absen, atau ringkasan angka.

---

## Langkah 1 — Pertanyaan pemantik (11.35, ±10 menit)

```
Kamu rekan guru yang berpengalaman merancang pembelajaran berbasis proyek (PjBL).

Saya guru [mapel] kelas [X / XI / XII] di sebuah SMA di Balikpapan.
Tujuan pembelajaran yang ingin dicapai: [tempel tujuan pembelajaran]

Usulkan 5 pertanyaan pemantik untuk proyek 3 minggu.
Syarat: dekat dengan kehidupan siswa di Balikpapan, tidak bisa dijawab hanya dengan
mencari di internet, dan menghasilkan produk yang bisa dipamerkan.

Jangan buat rancangan dulu. Tunggu saya memilih.
```

Kalau kurang cocok: `Usulkan 5 lagi, lebih dekat ke lingkungan sekolah.`

## Langkah 2 — Rancangan satu halaman (±10 menit)

```
Saya pilih pertanyaan nomor [n].

Susun rancangan proyek 3 minggu dalam satu halaman:
1. Pertanyaan pemantik
2. Produk akhir dan siapa yang akan melihatnya
3. Jadwal per minggu, dengan satu titik cek tiap minggu
4. Rubrik: 4 kriteria × 4 tingkat
5. Aturan AI untuk siswa per tahap, memakai skala 1 (tanpa AI) sampai 5 (eksplorasi AI)

Pakai bahasa yang mudah dipahami siswa [kelas].
```

Periksa sendiri: bisa dikerjakan dengan fasilitas sekolah? Rubrik menilai proses? Ada tahap tanpa AI?

**Skala AI (Perkins dkk., 2024):** 1 Tanpa AI · 2 AI untuk merencanakan · 3 Berkolaborasi dengan AI · 4 AI penuh · 5 Eksplorasi AI.

## Langkah 3 — Kritik & revisi (11.55, ±10 menit)

```
Sekarang berperanlah sebagai siswa kelas [XI] yang kritis dan sedikit malas.

Baca rancangan proyek di atas, lalu sebutkan:
1. Tiga bagian yang membosankan
2. Dua bagian yang bisa diselesaikan dengan menyalin jawaban AI
3. Satu hal yang membuat kamu benar-benar ingin mengerjakannya

Setelah itu, kembali menjadi rekan guru dan usulkan perbaikan untuk nomor 1 dan 2.
```

## Langkah 4 — Media interaktif (12.05, ±20 menit)

```
Buatkan media interaktif satu halaman untuk proyek ini: [simulasi / kuis / kalkulator / peta konsep].

Siswa bisa [apa yang dilakukan siswa: menggeser, mengisi angka, memilih jawaban],
lalu melihat [hasil yang ditampilkan].

Bahasa Indonesia. Tampilan sederhana, huruf besar, bisa dibuka di HP.
Jangan memakai data asli siswa.
```

- Gemini: pilih **Canvas** sebelum mengirim. Claude: hasil muncul di panel kanan.
- Coba langsung, lalu minta perbaikan **satu per satu**.
- Bagikan lewat tombol **Share / Publish**, salin tautannya ke dokumen kelompok.

### Kalau macet

| Masalah | Ketik |
|---|---|
| Tombol tidak berfungsi | `Saat saya klik tombol Mulai, tidak terjadi apa-apa. Perbaiki itu saja.` |
| Terlalu rumit | `Sederhanakan untuk siswa kelas X. Cukup satu layar, maksimal tiga tombol.` |
| Berantakan di HP | `Di layar HP tulisannya terpotong. Buat tampilan yang pas untuk layar kecil.` |
| Salah konsep | `Rumus di bagian ini keliru. Yang benar: [rumus]. Perbaiki tanpa mengubah tampilan.` |

## Presentasi (13.15, 3 menit per kelompok)

1. Pertanyaan pemantik
2. Demo media interaktif
3. Aturan AI per tahap
4. Satu hal yang diubah setelah dikritik AI

Umpan balik dari kelompok lain: **Suka** (ingin saya tiru) · **Tanya** (belum jelas) · **Usul** (saran perbaikan).

---

## Untuk narasumber — prompt demo

**Demo anak tangga 03 (Gemini Canvas):**
```
Buatkan simulasi gerak parabola untuk siswa kelas X. Siswa bisa menggeser sudut
lempar (0–90 derajat) dan kecepatan awal (5–30 m/s), lalu lintasannya tergambar
beserta jarak terjauh dan tinggi maksimum. Bahasa Indonesia, tampilan sederhana,
bisa dibuka di HP.
```
Lanjutan: `Angkanya terlalu kecil di HP, perbesar.` → `Tambahkan tombol untuk membandingkan dua lintasan.`

**Demo anak tangga 04 (Claude Code / Antigravity / Codex), di folder kosong:**
```
Buat aplikasi web kuis kelas sederhana: guru menulis 5 soal pilihan ganda,
siswa menjawab dari HP, lalu muncul papan skor. Simpan data di browser saja.
Jalankan, coba sendiri, dan perbaiki kalau ada error. Bahasa Indonesia.
```

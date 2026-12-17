---
theme: default
title: AI dan PjBL di Kelas — dari bertanya ke membuat
info: Materi ToT Guru & Tenaga Kependidikan, SMA Katolik A. Adisutjipto Balikpapan — Aidil Saputra Kirsan
colorSchema: light
favicon: /favicon.svg
aspectRatio: 16/9
canvasWidth: 1280
fonts:
  sans: Instrument Sans
  serif: Instrument Serif
  mono: DM Mono
  weights: '400,500,600,700'
  italic: true
transition: geser | geser-balik
drawings:
  persist: false
layout: cover
class: sampul
---

<div>
<p class="mono redup" style="font-size:16px;max-width:700px">Pelatihan Guru &amp; Tenaga Kependidikan (ToT)<br>SMA Katolik A. Adisutjipto, Balikpapan · Kamis, 17 Desember 2026</p>

# AI dan PjBL di kelas:<br><span class="biru">dari bertanya, ke membuat</span>

<p class="redup" style="font-size:23px;max-width:720px;margin-top:18px">Memakai AI untuk merancang proyek yang membuat siswa berpikir, bukan menyalin.</p>
</div>

<div class="tumpuk-3d">
<Benda3D nama="computer" :ukuran="170" :miring="-4" style="position:absolute;right:110px;top:0" />
<Benda3D nama="bulb" :ukuran="96" gerak="berayun" :tunda="0.25" :miring="12" style="position:absolute;right:250px;top:215px" />
<Benda3D nama="puzzle" :ukuran="92" gerak="putar" :tunda="0.45" :miring="-10" style="position:absolute;right:0;top:140px" />
<Benda3D nama="chat-bubble" :ukuran="74" :tunda="0.65" :miring="8" :bayang="false" style="position:absolute;right:40px;top:-14px" />
</div>

<SampulJalur />

<div class="meta">
<div>
<p><b>Aidil Saputra Kirsan, S.ST., M.Tr.Kom.</b></p>
<p class="redup">Dosen Sistem Informasi, Institut Teknologi Kalimantan</p>
</div>
<div style="text-align:right">
<p class="redup mono" style="font-size:14px">sesi 2 · sesi 3 · praktik · presentasi</p>
</div>
</div>

<!--
Pembuka: "Hari ini kita berjalan di satu jalur: setelah sesi psikologi anak kita kenali AI-nya, lalu PjBL-nya,
sesudah itu kita gabungkan: Bapak/Ibu merancang proyek dan membuat media dengan AI, lalu dipamerkan."
-->

---
bagian: Peta hari ini
---

# Empat sesi, <span class="biru">satu pertanyaan</span>

<div style="margin-top:34px">
<div class="baris" style="grid-template-columns:110px 260px 1fr;border-top:none" v-click>
<span class="label-kolom">09.30</span>
<span class="nama">Sesi 2 · AI</span>
<span class="ket">Cara kerja AI dan batasnya</span>
</div>
<div class="baris" style="grid-template-columns:110px 260px 1fr" v-click>
<span class="label-kolom">10.00</span>
<span class="nama">Sesi 3 · PjBL</span>
<span class="ket">Kenapa proyek makin penting</span>
</div>
<div class="baris" style="grid-template-columns:110px 260px 1fr" v-click>
<span class="label-kolom">10.15</span>
<span class="nama">Praktik</span>
<span class="ket">Satu rancangan, satu media</span>
</div>
<div class="baris" style="grid-template-columns:110px 260px 1fr" v-click>
<span class="label-kolom">11.15</span>
<span class="nama">Presentasi</span>
<span class="ket">Pamer hasil, saling memberi masukan</span>
</div>
</div>

<div v-click class="flex items-center gap-5" style="margin-top:22px">
<Benda3D nama="target" gerak="berayun" :ukuran="64" />
<p style="margin:0;font-size:24px;font-weight:700">Kalau AI bisa menjawab semua soal, <span class="biru">apa yang kita nilai?</span></p>
</div>

<!--
Ini pertanyaan yang kita bawa sepanjang hari. Sesi 1 (psikologi anak, 08.30) dibawakan narasumber lain — kaitkan di pembuka sesi ini.
-->

---
bagian: Kuis
---

# Kuis pra: <span class="biru">sebelum materi dimulai</span>

<div class="flex items-center gap-12" style="margin-top:44px">
<img src="/qr-kuis-pra.svg" alt="QR kuis pra" style="width:300px;height:300px">
<div>
<p class="label-kolom">pindai atau buka</p>
<p class="mono" style="font-size:24px;margin:8px 0">wayground.com/join</p>
<p class="mono redup" style="font-size:20px">kode <b style="color:#0b7a6e;font-size:44px">710334</b></p>
<p class="redup" style="font-size:20px;margin-top:24px">15 soal · ±13 menit · jawab apa adanya, ini bukan ujian.</p>
</div>
</div>

<!--
Kuis pra dikerjakan sekarang (atau 09.15–09.30). Soal kuis pasca nanti sama, supaya kenaikannya terlihat.
Practice link Wayground: peserta mengerjakan sendiri-sendiri, tidak perlu menunggu host.
-->

---
bagian: Pembuka
---

# Saya melihat AI dari sisi <span class="biru">kelas dan sisi pembuatnya</span>

<div class="grid gap-12" style="grid-template-columns: 280px 1fr; margin-top:30px; align-items:start">
<div class="potret"><img src="/aidil.png" alt="Aidil Saputra Kirsan"></div>
<div>
<div class="baris" style="grid-template-columns:140px 1fr;border-top:none" v-click>
<span class="label-kolom">kampus</span>
<span><span class="nama">Dosen Sistem Informasi ITK</span><br><span class="ket">Kepala Lab Inovasi Digital FSTI</span></span>
</div>
<div class="baris" style="grid-template-columns:140px 1fr" v-click>
<span class="label-kolom">industri</span>
<span><span class="nama"><img src="/myst-mark.svg" alt="" class="logo-sebaris"> Founder Myst Tech</span><br><span class="ket">pembuat GuruPintar, asisten AI guru</span></span>
</div>
<div class="baris" style="grid-template-columns:140px 1fr" v-click>
<span class="label-kolom">sehari-hari</span>
<span><span class="nama">Mengajar dan membuat aplikasi dengan AI</span></span>
</div>
</div>
</div>

<p class="sumber">Sumber: profil aidilsaputrakirsan.github.io.</p>

<!--
30 detik. Poinnya: saya mengajar dengan AI dan juga membangun aplikasi AI untuk guru, jadi saya tahu kuatnya dan batasnya.
-->

---
layout: center
class: malam
bagian: Sesi 2 · Pengenalan AI
---

<div style="max-width:1120px">
<p class="label-kolom">angkat tangan</p>

# Minggu ini, Bapak/Ibu memakai AI <span class="biru">untuk apa?</span>

<div style="margin-top:30px">
<PollingHidup />
</div>
</div>

<!--
POLLING HIDUP: peserta pindai QR (boleh pilih >1). Batang bertambah langsung. Sebelum acara klik "kosongkan" agar sisa gladi hilang.
Cadangan kalau internet mati: angkat tangan per butir.
SESI 2 = 30 MENIT: polling 2 · penebak kata 3 · tangga 4 · konteks 4 · demo Canvas 6 · data pribadi 4 · penutup 2 (+ pembuka ±3). Slide SimpleQA, demo agen, GuruPintar DISEMBUNYIKAN (hide: true) — tampilkan lagi kalau waktu longgar.
2 menit. Hitung kasar per butir. Hampir pasti yang terbanyak: membuat soal & modul ajar.
Catat: sebagian besar pemakaian masih "bertanya" — nanti jadi anak tangga 01.
-->

---
bagian: Sesi 2 · Otak AI
clicks: 3
---

# ChatGPT, Gemini, dan Claude pada dasarnya <span class="biru">menebak kata berikutnya</span>

<div style="margin-top:30px">
<TebakKata />
</div>

<!--
Model bahasa dilatih dari teks dalam jumlah sangat besar, lalu bekerja dengan satu cara: menebak kata berikutnya yang paling mungkin.
[klik 1] Untuk pertanyaan ini, ada beberapa kandidat angka (peluangnya ilustrasi).
[klik 2] Ia memilih yang paling mungkin, dan jawabannya terdengar sangat yakin.
[klik 3] Padahal ia tidak membaca penelitian itu. Halusinasi bukan berbohong, tapi menebak.
Kaitkan: siswa menyalin angka dan "sumber" palsu ke laporan — guru perlu kebiasaan bertanya "sumbernya mana?".
-->

---
hide: true
bagian: Sesi 2 · Otak AI
---

# AI seperti siswa saat ujian pilihan ganda: <span class="biru">menebak lebih untung daripada diam</span>

<div class="grid gap-12" style="grid-template-columns: 1.25fr 1fr; margin-top:30px">
<div>
<p class="redup" style="font-size:16px;margin-bottom:14px">Dua AI diberi 100 pertanyaan fakta yang sama:</p>
<TahuTidakTahu />
<p style="font-size:17px;margin-top:6px">Benarnya hampir sama. <b>AI A salah 75 kali, AI B hanya 26.</b></p>
</div>
<div style="padding-top:34px">
<p class="label-kolom">kenapa AI menebak?</p>

- Benar dapat nilai, **kosong dan salah sama-sama nol**
- Jadi menebak **selalu untung**, siswa maupun AI
- AI yang lebih baru mulai belajar bilang **“tidak tahu”**

</div>
</div>

<p class="sumber">Sumber: OpenAI, “Why language models hallucinate” (Sep 2025), tes SimpleQA. AI A = o4-mini, AI B = gpt-5-thinking-mini.</p>

<!--
Analogi ini biasanya langsung kena di guru: kalau salah tidak dikurangi nilainya, menebak selalu lebih untung.
Riset OpenAI menyimpulkan halusinasi muncul karena pelatihan dan penilaian model memberi nilai untuk menebak.
-->

---
bagian: Sesi 2 · Tangga pemakaian AI
clicks: 5
---

# Ada empat anak tangga <span class="biru">memakai AI sebagai guru</span>

<div style="margin-top:22px">
<TanggaAI />
</div>

<!--
[klik 1–4] satu per satu. Tanyakan: "siapa yang sudah pernah di anak tangga 02?" (NotebookLM/Gems).
[klik 5] Kebanyakan kita masih di 01. Hari ini: praktik di 03, dan saya demokan 04.
Catatan: nama produk bisa berubah cepat; cek ulang mana yang gratis sebelum acara.
-->

---
bagian: Sesi 2 · Anak tangga 02
---

# Hasil AI hanya sebaik <span class="biru">konteks yang kita berikan</span>

<div class="grid gap-10" style="grid-template-columns: 1fr 1.35fr; margin-top:30px; align-items:start">
<div>
<p class="label-kolom">yang biasa kita ketik</p>
<p class="prompt" style="margin-top:10px">Buatkan soal tentang ekosistem.</p>
<p class="redup" style="font-size:18px;margin-top:16px">Tanpa konteks, AI mengisi dengan <b>tebakan rata-rata</b>.</p>
</div>
<div>
<p class="label-kolom">yang memberi konteks</p>
<p class="prompt" style="margin-top:10px"><span class="catatan"># peran</span><br>
Kamu rekan guru Biologi yang berpengalaman.<br>
<span class="catatan"># konteks kelas</span><br>
Saya mengajar kelas X di Balikpapan, 32 siswa. Separuh kelas<br>
masih kesulitan membaca grafik.<br>
<span class="catatan"># tugas</span><br>
Buat 5 soal tentang ekosistem mangrove di pesisir Balikpapan.<br>
<span class="catatan"># format</span><br>
2 soal membaca grafik, 3 soal uraian singkat, sertakan kunci.<br>
<span class="catatan"># batasan</span><br>
Jangan mengarang angka. Kalau butuh data, tulis [isi data].</p>
</div>
</div>

<!--
Lima bagian: peran, konteks kelas, tugas, format, batasan. Tidak perlu hafal; template-nya dibagikan saat praktik.
"Jangan mengarang angka" langsung menjawab masalah halusinasi tadi.
Tingkat berikutnya dari anak tangga 02: unggah dokumen sendiri (buku, modul) ke NotebookLM/Gems/Projects.
-->

---
bagian: Sesi 2 · Anak tangga 03
clicks: 1
---

# Satu paragraf, <span class="biru">jadi media untuk siswa</span>

<div class="grid" style="grid-template-columns: 880px 1fr; gap:24px; margin-top:18px; align-items:start">
<Tangkapan v-if="$clicks < 1 || $renderContext === 'print'" video="/demo-canvas.mp4" src="/demo-canvas.jpg" label="Rekaman Gemini Canvas: dari perintah ke simulasi gerak parabola · klik untuk mencoba langsung" :tinggi="442" />
<figure v-else style="margin:0"><iframe src="./sim/parabola.html" title="Simulasi gerak parabola" style="width:100%;height:442px;border:1px solid #cbd0d9;border-radius:14px;background:#fff;display:block"></iframe><figcaption class="redup" style="font-size:14px;margin-top:6px">Coba langsung: geser sudut dan kecepatan, lalu luncurkan bola</figcaption></figure>
<div class="langkah-demo">
<p class="label-kolom">yang terjadi</p>
<ol>
<li>Tulis permintaan dalam <b>bahasa biasa</b></li>
<li>AI membuat <b>halaman interaktif</b></li>
<li>Coba, lalu <b>minta perbaikan</b></li>
<li>Bagikan lewat <b>tautan</b></li>
</ol>
<p class="redup catatan-demo">Juga: Claude Artifacts, ChatGPT Canvas. Tanpa menulis kode.</p>
</div>
</div>

<!--
DEMO 3–4 menit. Siapkan rekaman cadangan kalau Wi-Fi bermasalah.
Prompt demo ada di LEMBAR-PRAKTIK.md (bagian Demo).
Ini anak tangga yang kita praktikkan siang nanti.
-->

---
hide: true
bagian: Sesi 2 · Anak tangga 04
---

# Agen AI: <span class="biru">menulis, menjalankan, memperbaiki</span>

<div class="grid" style="grid-template-columns: 714px 1fr; gap:28px; margin-top:18px; align-items:start">
<Tangkapan video="/demo-agen.mp4" src="/demo-agen.jpg" label="Rekaman agen AI: dari satu perintah ke aplikasi kuis kelas" :tinggi="442" />
<div class="langkah-demo">
<p class="label-kolom">bedanya dengan anak tangga 03</p>
<ol>
<li>Membuat <b>rencana</b>, lalu <b>aplikasi utuh</b></li>
<li>Menjalankan dan <b>memperbaiki sendiri</b></li>
<li>Perlu <b>instalasi</b> dan umumnya <b>berbayar</b></li>
</ol>
<p class="redup catatan-demo">Claude Code, Antigravity, Codex. Cocok untuk Informatika.</p>
</div>
</div>

<!--
DEMO 5–6 menit. Jangan terlalu teknis: tunjukkan perintah dalam bahasa Indonesia → agen membuat rencana → menulis berkas → membuka hasilnya.
Pesan: ini bukan untuk semua guru hari ini, tapi menunjukkan arah. Siswa kelas XI–XII sudah bisa memakainya di proyek Informatika/KKA.
-->

---
bagian: Sesi 2 · Batas
---

# Satu hal yang tidak boleh diserahkan ke AI: <span class="biru">data pribadi siswa</span>

<div class="grid gap-12" style="grid-template-columns: 1fr 1fr; margin-top:34px">
<div>
<p class="label-kolom merah">jangan dimasukkan</p>

- Nama + nilai atau catatan perilaku
- NIK, NISN, alamat, nomor HP
- Foto wajah, catatan BK

</div>
<div>
<p class="label-kolom">gantinya</p>

- **“Siswa A”** atau nomor absen
- **Ringkasan**: “8 dari 32 belum tuntas”
- **Hapus nama** dari berkas karya

</div>
</div>

<Benda3D nama="lock" gerak="berayun" :ukuran="130" class="absolute" style="right:90px;bottom:70px" />

<p class="sumber">Rujukan: UU No. 27/2022 tentang Pelindungan Data Pribadi (data anak = data spesifik).</p>

<!--
Pertanyaan pancingan: "Siapa yang pernah menempel daftar nilai lengkap dengan nama ke ChatGPT?"
Bukan untuk menakuti — cukup kebiasaan: anonimkan dulu, baru tempel.
-->

---
hide: true
bagian: Sesi 2 · Contoh di sekolah
---

# Sekolah yang memakai AI perlu <span class="biru">aturan tertulis dan catatan pemakaian</span>

<div class="grid gap-10" style="grid-template-columns: 1.1fr 1fr; margin-top:26px">
<Tangkapan src="/gurupintar-admin.jpg" video="/gurupintar-admin.mp4" label="Panel admin GuruPintar — tab Prompt AI" :tinggi="380" :zoom="1.38" />
<div>

- Setiap fitur punya **perintah tertulis**
- Setiap pemakaian **tercatat**
- Nilai akhir **tetap di tangan guru**

<div class="grid" style="grid-template-columns:1fr 1fr;gap:24px;margin-top:22px">
<div class="angka-baris"><p class="sorot-kecil">170</p><p class="redup">permintaan AI tercatat</p></div>
<div class="angka-baris"><p class="sorot-kecil">315.382</p><p class="redup">token tercatat</p></div>
</div>

</div>
</div>

<p class="sumber">Sumber: panel admin GuruPintar (produk Myst Tech), 11 Nov 2026 — angka agregat, tanpa data guru atau siswa.</p>

<!--
Bukan untuk jualan. Pesannya: sekolah tidak perlu aplikasi khusus untuk memulai — cukup aturan tertulis
(boleh untuk apa, tidak boleh untuk apa) dan kebiasaan mencatat. Ini juga yang nanti kita tulis di rancangan proyek: aturan AI untuk siswa.
-->

---
layout: center
class: malam
bagian: Sesi 2 · Penutup
---

<div class="flex items-center gap-10" style="max-width:1080px">
<RobotAI pose="pikir" :ukuran="250" />
<div>

# Kalau jawaban bisa dibuat AI dalam sepuluh detik, <span class="biru">apa yang sebenarnya kita nilai?</span>

<p class="redup" style="font-size:22px;margin-top:26px;max-width:860px">Kita jawab sekarang, di Sesi 3.</p>
</div>
</div>

<!--
Jembatan langsung ke Sesi 3 (tanpa jeda). Sambungkan dengan Sesi 1 psikologi anak: cara anak belajar → kenapa proyek.
Pertanyaan cadangan: "Bagaimana kalau siswa tetap menyalin dari AI?" → jawabannya di Sesi 3 (desain tugas).
-->

---
layout: center
class: malam
bagian: Sesi 3 · PjBL
---

<div class="flex items-center gap-10" style="max-width:1080px">
<Benda3D nama="bulb" gerak="berayun" :ukuran="170" />
<div>
<p class="label-kolom">sesi 3 · project based learning</p>

# Jawabannya: nilai <span class="biru">prosesnya dan karyanya</span>, bukan hanya jawaban akhirnya

</div>
</div>

<!--
Kembali ke pertanyaan penutup Sesi 2. Satu kalimat jawaban, lalu kita bongkar.
SESI 3 = 15 MENIT: slide ini 1 mnt · langkah PjBL 6 mnt · skala AI 4 mnt · contoh proyek 3 mnt, lalu langsung praktik.
Slide "yang bergeser", "tujuh elemen", "jejak belajar", "kurikulum" DISEMBUNYIKAN (hide: true); sebut lisan saja:
- Tugas yang mudah disalin AI (ringkasan, esai umum) perlu diubah jadi tugas berbasis konteks lokal + proses.
- Gold Standard PBL: pertanyaan menantang, inkuiri berkelanjutan, autentik, suara siswa, refleksi, kritik & revisi, produk publik.
- Nilai jejak belajar (draf, catatan, refleksi), bukan hanya produk.
- Sejalan dengan pembelajaran mendalam & kokurikuler (Permendikdasmen 13/2025 — verifikasi).
-->

---
hide: true
bagian: Sesi 3 · Yang bergeser
---

# Tugas yang mudah disalin dari AI <span class="biru">perlu diubah bentuknya</span>

<div class="dua-arah">
<div v-click><span class="dulu">Esai di rumah, dinilai hasil akhir</span><span class="panah-teks" /><span class="kini">Esai bertahap, draf dan umpan balik di kelas</span></div>
<div v-click><span class="dulu">Jawaban ada di buku atau internet</span><span class="panah-teks" /><span class="kini">Pertanyaan tentang sekolah dan kota sendiri</span></div>
<div v-click><span class="dulu">Laporan dikumpulkan ke guru</span><span class="panah-teks" /><span class="kini">Karya dipamerkan ke orang lain</span></div>
<div v-click><span class="dulu">AI dilarang, dipakai diam-diam</span><span class="panah-teks" /><span class="kini">Aturan AI per tahap, ditulis terbuka</span></div>
</div>

<!--
Keempat perubahan ini adalah ciri PjBL. Jadi PjBL bukan metode baru yang menambah beban — ia jawaban yang paling masuk akal untuk era AI.
-->

---
hide: true
bagian: Sesi 3 · Tujuh elemen
clicks: 8
---

# Proyek yang baik punya tujuh elemen, <span class="biru">dan semuanya sulit disalin dari AI</span>

<div style="margin-top:20px">
<RodaPjBL />
</div>

<p class="sumber">Sumber: PBLWorks (Buck Institute for Education), Gold Standard PBL: Essential Project Design Elements.</p>

<!--
[klik 1–7] satu elemen per klik, fokus pada kalimat "di era AI".
[klik 8] Tiga elemen paling sulit diserahkan ke AI: refleksi, kritik & revisi, produk publik.
Pesan: kalau bobot nilai ada di tiga bagian ini, menyalin dari AI tidak lagi menguntungkan.
-->

---
bagian: Sesi 3 · Langkah PjBL
clicks: 7
---

# Di setiap langkah PjBL, <span class="biru">AI punya peran yang berbeda</span>

<div style="margin-top:22px">
<AlurPjBL />
</div>

<p class="sumber">Langkah mengikuti sintaks model PjBL yang dipakai dalam panduan Kemendikbud.</p>

<!--
Ini slide inti Sesi 3. Satu klik per langkah; bacakan kolom guru, lalu kolom siswa, lalu "tetap manusia".
[klik 7] Kesimpulan: guru paling terbantu di merancang (01–03), siswa paling terbantu di membuat (04).
-->

---
bagian: Sesi 3 · Aturan AI untuk siswa
clicks: 6
---

# Ganti “boleh atau tidak” dengan <span class="biru">“sampai tingkat berapa”</span>

<div style="margin-top:34px">
<SkalaAI />
</div>

<p class="sumber">Sumber: Perkins, M., Furze, L., Roe, J., &amp; MacVaugh, J. (2024). The AI Assessment Scale (AIAS). <i>Journal of University Teaching and Learning Practice</i>, 21(6).</p>

<!--
Skala ini dipakai banyak sekolah dan kampus di luar negeri. Kita adaptasi namanya ke bahasa Indonesia.
[klik 1–5] tiap tingkat. [klik 6] Satu proyek PjBL memakai tingkat berbeda per tahap — tulis di lembar tugas.
-->

---
bagian: Sesi 3 · Contoh proyek
---

# Pertanyaan pemantik yang baik <span class="biru">dimulai dari sekitar sekolah</span>

<div style="margin-top:28px">
<div class="baris" style="grid-template-columns:200px 1fr 330px;border-top:none" v-click>
<span class="label-kolom">fisika · biologi</span>
<span class="nama">Seberapa panas halaman sekolah kita, dan bagaimana mendinginkannya?</span>
<span class="ket">ukur suhu → simulasi peneduh</span>
</div>
<div class="baris" style="grid-template-columns:200px 1fr 330px" v-click>
<span class="label-kolom">ekonomi · matematika</span>
<span class="nama">Ke mana perginya uang jajan satu kelas sebulan?</span>
<span class="ket">survei → kalkulator anggaran</span>
</div>
<div class="baris" style="grid-template-columns:200px 1fr 330px" v-click>
<span class="label-kolom">bahasa</span>
<span class="nama">Bagaimana mengenalkan kuliner Balikpapan ke pendatang?</span>
<span class="ket">wawancara → buku saku digital</span>
</div>
<div class="baris" style="grid-template-columns:200px 1fr 330px" v-click>
<span class="label-kolom">sejarah · agama · ppkn</span>
<span class="nama">Cerita orang tua sekitar kita apa yang belum tercatat?</span>
<span class="ket">wawancara → peta cerita digital</span>
</div>
</div>

<!--
Semua contoh punya data yang hanya bisa diambil siswa sendiri (suhu, survei, wawancara) — AI tidak punya datanya.
AI dipakai di bagian membuat produk. Minta peserta memikirkan versi untuk mapelnya; ini bahan praktik.
SMP juga bisa: pertanyaannya sama, cakupannya diperkecil.
-->

---
hide: true
bagian: Sesi 3 · Penilaian
---

# Yang dinilai bukan hanya karya akhir, <span class="biru">tapi jejak belajarnya</span>

<div style="margin-top:30px">
<div class="baris" style="grid-template-columns:64px 300px 1fr;border-top:none" v-click>
<span class="no">01</span><span class="nama">Catatan mingguan</span><span class="ket">Dikerjakan, macet, rencana</span>
</div>
<div class="baris" style="grid-template-columns:64px 300px 1fr" v-click>
<span class="no">02</span><span class="nama">Versi karya</span><span class="ket">Draf 1, 2, 3, final</span>
</div>
<div class="baris" style="grid-template-columns:64px 300px 1fr" v-click>
<span class="no">03</span><span class="nama">Lembar jejak AI</span><span class="ket">Perintah, jawaban AI, yang diubah siswa</span>
</div>
<div class="baris" style="grid-template-columns:64px 300px 1fr" v-click>
<span class="no">04</span><span class="nama">Presentasi &amp; tanya jawab</span><span class="ket">Bisa menjelaskan “kenapa begini”</span>
</div>
</div>

<!--
Lembar jejak AI = cara paling sederhana membuat pemakaian AI terlihat, bukan disembunyikan.
Siswa yang jujur menulis jejak AI tidak dihukum; yang dinilai adalah penilaian kritisnya terhadap jawaban AI.
-->

---
hide: true
bagian: Sesi 3 · Kurikulum
---

# PjBL sejalan dengan <span class="biru">arah kurikulum sekarang</span>

<div class="grid gap-12" style="grid-template-columns: repeat(3, 1fr); margin-top:40px">
<div v-click>
<p class="label-kolom">pembelajaran mendalam</p>
<p style="font-size:22px;font-weight:700;margin-top:8px;line-height:1.3">Berkesadaran, bermakna, menggembirakan</p>

</div>
<div v-click>
<p class="label-kolom">kokurikuler</p>
<p style="font-size:22px;font-weight:700;margin-top:8px;line-height:1.3">Kegiatan lintas mapel berbasis proyek</p>
</div>
<div v-click>
<p class="label-kolom">koding &amp; kecerdasan artifisial</p>
<p style="font-size:22px;font-weight:700;margin-top:8px;line-height:1.3">Mata pelajaran pilihan baru</p>

</div>
</div>

<p class="sumber">Rujukan: Permendikdasmen No. 13/2025 tentang Kurikulum — cek ulang sebelum acara.</p>

<!--
Jangan terlalu lama di sini — cukup untuk menunjukkan bahwa PjBL bukan "tambahan", tapi selaras kebijakan.
VERIFIKASI nomor regulasi & istilah sebelum tampil.
-->

---
layout: center
class: malam
bagian: Praktik
---

<div class="flex items-center gap-10" style="max-width:1080px">
<RobotAI pose="kerja" :ukuran="250" />
<div>
<p class="label-kolom">10.15 · praktik</p>

# Satu jam ke depan: <span class="biru">satu rancangan proyek, satu media interaktif</span>

<p class="redup" style="font-size:22px;margin-top:22px">Buka <b>gemini.google.com</b> atau <b>claude.ai</b>.</p>
</div>
</div>

<!--
Bentuk kelompok 3–4 guru per rumpun mapel. Guru SMP gabung ke kelompok sesuai mapel atau buat kelompok sendiri.
Pastikan minimal satu orang per kelompok sudah bisa login.
-->

---
bagian: Praktik · Alur
---

# Empat langkah dalam <span class="biru">enam puluh menit</span>

<div style="margin-top:44px">
<JadwalPraktik />
</div>

<div class="grid gap-12" style="grid-template-columns: 1fr 1fr; margin-top:34px">
<p style="margin:0;font-size:19px"><span class="label-kolom">dikumpulkan</span><br>Rancangan 1 halaman + tautan media</p>
<div class="ikuti"><img src="/qr-praktik.svg" alt="QR lembar praktik" style="width:120px;height:120px"><div><p class="label-kolom">lembar praktik · pindai</p><p style="font-size:19px"><b>Semua perintah, tinggal salin</b></p><p class="mono redup" style="font-size:14px">myst-tech.com/presentasi-PJBL-AI/praktik</p></div></div>
</div>

<!--
QR → https://myst-tech.com/presentasi-PJBL-AI/praktik/ (public/praktik/index.html). Minta peserta memindai sekarang.
-->

---
bagian: Praktik · Langkah 1
class: vt
---

# Langkah 1: minta AI mengusulkan <span class="biru">pertanyaan pemantik</span>

<div class="grid gap-10" style="grid-template-columns: 1.5fr 1fr; margin-top:28px; align-items:start">
<p class="prompt">Kamu rekan guru yang berpengalaman merancang<br>
pembelajaran berbasis proyek (PjBL).<br>
<br>
Saya guru <span class="isian">[mapel]</span> kelas <span class="isian">[X / XI / XII]</span> di sebuah SMA<br>
di Balikpapan. Tujuan pembelajaran yang ingin dicapai:<br>
<span class="isian">[tempel tujuan pembelajaran]</span><br>
<br>
Usulkan 5 pertanyaan pemantik untuk proyek 3 minggu.<br>
Syarat: dekat dengan kehidupan siswa di Balikpapan,<br>
tidak bisa dijawab hanya dengan mencari di internet,<br>
dan menghasilkan produk yang bisa dipamerkan.<br>
<br>
Jangan buat rancangan dulu. Tunggu saya memilih.</p>
<div>
<p class="label-kolom">tips</p>

- Isi bagian **biru**
- Kurang cocok? **“usulkan 5 lagi”**
- Pilih satu

<HitungMundur :menit="10" label="langkah 1 · 10 menit" style="margin-top:26px" />

</div>
</div>

<!--
± 10 menit. Keliling ke kelompok; bantu yang usulannya terlalu umum.
-->

---
bagian: Praktik · Langkah 2
class: vt
transition: view-transition
---

# Langkah 2: susun rancangan proyek <span class="biru">dalam satu halaman</span>

<div class="grid gap-10" style="grid-template-columns: 1.5fr 1fr; margin-top:28px; align-items:start">
<p class="prompt">Saya pilih pertanyaan nomor <span class="isian">[n]</span>.<br>
<br>
Susun rancangan proyek 3 minggu dalam satu halaman:<br>
1. Pertanyaan pemantik<br>
2. Produk akhir dan siapa yang akan melihatnya<br>
3. Jadwal per minggu, dengan satu titik cek tiap minggu<br>
4. Rubrik: 4 kriteria × 4 tingkat<br>
5. Aturan AI untuk siswa per tahap, memakai skala<br>
&nbsp;&nbsp;&nbsp;1 (tanpa AI) sampai 5 (eksplorasi AI)<br>
<br>
Pakai bahasa yang mudah dipahami siswa<br>
<span class="isian">[kelas]</span>.</p>
<div>
<p class="label-kolom">periksa sendiri</p>

- **Bisa dikerjakan** di sekolah?
- Rubrik menilai **proses**?
- Ada tahap **tanpa AI**?

<HitungMundur :menit="10" label="langkah 2 · 10 menit" style="margin-top:26px" />

</div>
</div>

<!--
± 10 menit. Salin hasilnya ke Google Docs kelompok — ini yang dipresentasikan.
-->

---
bagian: Praktik · Langkah 3
class: vt
transition: view-transition
---

# Langkah 3: suruh AI <span class="biru">mengkritik rancangan Bapak/Ibu sendiri</span>

<div class="grid gap-10" style="grid-template-columns: 1.5fr 1fr; margin-top:28px; align-items:start">
<p class="prompt">Sekarang berperanlah sebagai siswa kelas <span class="isian">[XI]</span><br>
yang kritis dan sedikit malas.<br>
<br>
Baca rancangan proyek di atas, lalu sebutkan:<br>
1. Tiga bagian yang membosankan<br>
2. Dua bagian yang bisa diselesaikan dengan<br>
&nbsp;&nbsp;&nbsp;menyalin jawaban AI<br>
3. Satu hal yang membuat kamu benar-benar<br>
&nbsp;&nbsp;&nbsp;ingin mengerjakannya<br>
<br>
Setelah itu, kembali menjadi rekan guru dan<br>
usulkan perbaikan untuk nomor 1 dan 2.</p>
<div>
<p class="label-kolom">kenapa</p>

<p style="font-size:19px;margin-top:8px">Elemen <b>kritik &amp; revisi</b>, dicoba guru dulu.</p>
<HitungMundur :menit="10" label="langkah 3 · 10 menit" style="margin-top:26px" />

</div>
</div>

<!--
± 10 menit. Ini biasanya bagian yang paling disukai peserta — jawabannya sering lucu dan tepat sasaran.
-->

---
bagian: Praktik · Langkah 4
class: vt
transition: view-transition
---

# Langkah 4: buat satu media interaktif <span class="biru">untuk proyek itu</span>

<div class="grid gap-10" style="grid-template-columns: 1.5fr 1fr; margin-top:28px; align-items:start">
<p class="prompt">Buatkan media interaktif satu halaman untuk<br>
proyek ini: <span class="isian">[simulasi / kuis / kalkulator / peta konsep]</span>.<br>
<br>
Siswa bisa <span class="isian">[apa yang dilakukan siswa: menggeser,<br>
mengisi angka, memilih jawaban]</span>, lalu melihat<br>
<span class="isian">[hasil yang ditampilkan]</span>.<br>
<br>
Bahasa Indonesia. Tampilan sederhana, huruf besar,<br>
bisa dibuka di HP. Jangan memakai data asli siswa.</p>
<div>
<p class="label-kolom">di mana</p>

- **Gemini:** pilih **Canvas**
- **Claude:** panel kanan
- Bagikan: **Share / Publish**

<HitungMundur :menit="20" label="langkah 4 · 20 menit" style="margin-top:26px" />

</div>
</div>

<!--
± 20 menit. Ini anak tangga 03. Kelompok yang cepat: tambahkan fitur kedua, atau buat versi untuk siswa SMP.
-->

---
bagian: Praktik · Kalau macet
---

# Kalau hasilnya belum sesuai, <span class="biru">jelaskan apa yang terlihat</span>

<RobotAI pose="macet" :ukuran="190" class="absolute" style="right:50px;bottom:30px" />

<div style="margin-top:30px">
<div class="baris" style="grid-template-columns:330px 1fr;border-top:none">
<span class="nama">Tombolnya tidak berfungsi</span>
<span class="ket"><span class="mono" style="color:#1f62d6">“Saat saya klik tombol Mulai, tidak terjadi apa-apa. Perbaiki itu saja.”</span></span>
</div>
<div class="baris" style="grid-template-columns:330px 1fr">
<span class="nama">Terlalu rumit untuk siswa</span>
<span class="ket"><span class="mono" style="color:#1f62d6">“Sederhanakan untuk siswa kelas X. Cukup satu layar, maksimal tiga tombol.”</span></span>
</div>
<div class="baris" style="grid-template-columns:330px 1fr">
<span class="nama">Tampilannya berantakan di HP</span>
<span class="ket"><span class="mono" style="color:#1f62d6">“Di layar HP tulisannya terpotong. Buat tampilan yang pas untuk layar kecil.”</span></span>
</div>
<div class="baris" style="grid-template-columns:330px 1fr">
<span class="nama">Isinya salah konsep</span>
<span class="ket"><span class="mono" style="color:#1f62d6">“Rumus di bagian ini keliru. Yang benar: [rumus]. Perbaiki tanpa mengubah tampilan.”</span></span>
</div>
</div>

<p style="margin-top:26px;font-size:20px;padding-right:200px"><b>Satu perbaikan per pesan.</b></p>

<!--
Baris terakhir penting: guru adalah pemilik konsep. AI salah konsep → guru yang membetulkan. Ini peran yang tidak tergantikan.
-->

---
bagian: Kuis pasca
---

# Kuis pasca: <span class="biru">apa yang bertambah hari ini?</span>

<div class="flex items-center gap-12" style="margin-top:44px">
<img src="/qr-kuis-pasca.svg" alt="QR kuis pasca" style="width:300px;height:300px">
<div>
<p class="label-kolom">pindai atau buka</p>
<p class="mono" style="font-size:24px;margin:8px 0">wayground.com/join</p>
<p class="mono redup" style="font-size:20px">kode <b style="color:#0b7a6e;font-size:44px">254494</b></p>
<p class="redup" style="font-size:20px;margin-top:24px">15 soal yang sama dengan kuis pra · ±13 menit.</p>
</div>
</div>

<!--
Kuis pasca. Soal sama dengan kuis pra; setelah selesai, tunjukkan perbandingan rata-rata pra vs pasca kalau sempat.
-->

---
bagian: Presentasi · 11.15
---

# Tiga menit per kelompok, <span class="biru">lalu umpan balik</span>

<div class="grid gap-14" style="grid-template-columns: 1fr 1fr; margin-top:34px">
<div>
<p class="label-kolom">yang dipresentasikan</p>
<div class="baris" style="grid-template-columns:54px 1fr;border-top:none"><span class="no">01</span><span class="nama" style="font-size:21px">Pertanyaan pemantik</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">02</span><span class="nama" style="font-size:21px">Demo media interaktif</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">03</span><span class="nama" style="font-size:21px">Aturan AI per tahap</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">04</span><span class="nama" style="font-size:21px">Satu hal yang diubah setelah dikritik AI</span></div>
</div>
<div>
<p class="label-kolom">umpan balik dari kelompok lain</p>
<div class="baris" style="grid-template-columns:120px 1fr;border-top:none"><span class="nama aksen" style="font-size:21px">Suka</span><span class="ket">Yang ingin ditiru</span></div>
<div class="baris" style="grid-template-columns:120px 1fr"><span class="nama aksen" style="font-size:21px">Tanya</span><span class="ket">Yang belum jelas</span></div>
<div class="baris" style="grid-template-columns:120px 1fr"><span class="nama aksen" style="font-size:21px">Usul</span><span class="ket">Satu saran</span></div>
<HitungMundur :menit="3" label="waktu presentasi" style="margin-top:26px" />
</div>
</div>

<!--
Protokol umpan balik yang sama bisa dipakai guru di kelas saat siswa memamerkan proyek (elemen kritik & revisi + produk publik).
Jaga waktu: 45 menit (11.15–12.00), kemungkinan 6–8 kelompok; sisakan ±5 menit untuk refleksi + kuis pasca.
-->

---
bagian: Penutup
---

# Mulai dari <span class="biru">satu proyek, satu kelas, satu semester</span>

<div class="grid gap-14" style="grid-template-columns: 1.3fr 1fr; margin-top:34px">
<div>
<p class="label-kolom">refleksi sebelum pulang</p>
<div class="baris" style="grid-template-columns:54px 1fr;border-top:none"><span class="no">01</span><span class="ket" style="color:#10131a;font-size:20px">Anak tangga AI mana yang saya coba?</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">02</span><span class="ket" style="color:#10131a;font-size:20px">Tugas mana yang mudah disalin AI?</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">03</span><span class="ket" style="color:#10131a;font-size:20px">Kapan proyek ini saya jalankan?</span></div>
</div>
<div>
<p class="label-kolom">kontak</p>
<p style="margin-top:6px">aidil@lecturer.itk.ac.id</p>
<RobotAI pose="halo" :ukuran="150" cermin style="margin:-6px 0 -4px -20px" />
<div class="ikuti" style="margin-top:10px">
<img src="/qr-instagram.svg" alt="QR ke Instagram @aidilsaputrakirsan">
<div><p><b>Konten edukasi AI</b> <span class="mono aksen">@aidilsaputrakirsan</span></p><p class="redup">Instagram · pindai dengan kamera HP</p></div>
</div>
</div>
</div>

<!--
Penutup sebelum closing panitia. Terima kasih kepada sekolah dan penyelenggara.
-->

---
bagian: Referensi
---

# Sumber

<div style="margin-top:28px;font-size:16.5px">

- OpenAI (Sep 2025). *Why language models hallucinate*. Data SimpleQA dari GPT-5 system card.
- PBLWorks / Buck Institute for Education. *Gold Standard PBL: Essential Project Design Elements*.
- Perkins, M., Furze, L., Roe, J., &amp; MacVaugh, J. (2024). The AI Assessment Scale (AIAS): A framework for ethical integration of generative AI in educational assessment. *Journal of University Teaching and Learning Practice*, 21(6).
- Kemendikbud. Panduan model pembelajaran berbasis proyek (sintaks PjBL).
- Permendikdasmen No. 13 Tahun 2025 tentang perubahan atas Permendikbudristek No. 12 Tahun 2024 tentang Kurikulum.
- UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi.
- Panel admin GuruPintar (Myst Tech), 11 Nov 2026 — data agregat.
- Objek 3D: 3dicons.co oleh Vijay Verma (CC0). Animasi robot: LottieFiles (Lottie Simple License).

</div>

<p class="sumber">DRAF — nomor regulasi dan nama produk AI dicek ulang sebelum acara.</p>

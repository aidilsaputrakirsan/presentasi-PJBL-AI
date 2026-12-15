---
theme: default
title: AI dan PjBL di Kelas — dari bertanya ke membuat
info: Materi ToT Guru & Tenaga Kependidikan, SMA Katolik A. Adisutjipto Balikpapan — Aidil Saputra Kirsan
colorSchema: light
favicon: /favicon.svg
aspectRatio: 16/9
canvasWidth: 1280
fonts:
  sans: Plus Jakarta Sans
  mono: JetBrains Mono
  weights: '400,500,600,700,800'
  italic: true
transition: fade
drawings:
  persist: false
layout: cover
class: sampul
---

<div>
<p class="mono redup" style="font-size:16px;max-width:700px">Pelatihan Guru &amp; Tenaga Kependidikan (ToT)<br>SMA Katolik A. Adisutjipto, Balikpapan · Kamis, 17 Desember 2026</p>

# AI dan PjBL di kelas: <span class="biru">dari bertanya, ke membuat</span>

<p class="redup" style="font-size:23px;max-width:880px;margin-top:18px">Memakai AI untuk merancang proyek yang membuat siswa berpikir, bukan menyalin.</p>
</div>

<div class="tumpuk-3d">
<Benda3D nama="computer" :ukuran="170" :miring="-4" style="position:absolute;right:110px;top:0" />
<Benda3D nama="bulb" :ukuran="96" gerak="berayun" :tunda="0.25" :miring="12" style="position:absolute;right:300px;top:120px" />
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
<p class="redup mono" style="font-size:14px">sesi 1 · sesi 3 · praktik · presentasi</p>
</div>
</div>

<!--
Pembuka: "Hari ini kita berjalan di satu jalur: pagi kita kenali AI-nya, setelah coffee break kita kenali PjBL-nya,
siang kita gabungkan: Bapak/Ibu merancang proyek dan membuat media dengan AI, lalu dipamerkan."
-->

---
bagian: Peta hari ini
---

# Empat sesi, <span class="biru">satu pertanyaan</span>

<div style="margin-top:34px">
<div class="baris" style="grid-template-columns:110px 260px 1fr;border-top:none" v-click>
<span class="label-kolom">08.30</span>
<span class="nama">Sesi 1 · AI</span>
<span class="ket">Apa yang sebenarnya dikerjakan AI, dan sampai mana guru bisa memakainya.</span>
</div>
<div class="baris" style="grid-template-columns:110px 260px 1fr" v-click>
<span class="label-kolom">10.45</span>
<span class="nama">Sesi 3 · PjBL</span>
<span class="ket">Kenapa pembelajaran berbasis proyek makin penting saat jawaban bisa dibuat AI.</span>
</div>
<div class="baris" style="grid-template-columns:110px 260px 1fr" v-click>
<span class="label-kolom">11.30</span>
<span class="nama">Praktik</span>
<span class="ket">Merancang satu proyek dan membuat satu media interaktif bersama AI.</span>
</div>
<div class="baris" style="grid-template-columns:110px 260px 1fr" v-click>
<span class="label-kolom">13.15</span>
<span class="nama">Presentasi</span>
<span class="ket">Setiap kelompok memamerkan hasilnya dan saling memberi umpan balik.</span>
</div>
</div>

<div v-click class="flex items-center gap-5" style="margin-top:22px">
<Benda3D nama="target" gerak="berayun" :ukuran="64" />
<p style="margin:0;font-size:24px;font-weight:700">Kalau AI bisa menjawab hampir semua soal, <span class="biru">apa yang sebenarnya perlu kita ajarkan dan nilai?</span></p>
</div>

<!--
Ini pertanyaan yang kita bawa sepanjang hari. Sesi 2 (psikologi anak) dibawakan narasumber lain — kaitkan di akhir sesi 1.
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
<span><span class="nama">Dosen Sistem Informasi ITK</span><br><span class="ket">sejak 2020 · Kepala Lab Inovasi Digital FSTI</span></span>
</div>
<div class="baris" style="grid-template-columns:140px 1fr" v-click>
<span class="label-kolom">industri</span>
<span><span class="nama"><img src="/myst-mark.svg" alt="" class="logo-sebaris"> Founder Myst Tech</span><br><span class="ket">membangun GuruPintar, asisten AI untuk guru</span></span>
</div>
<div class="baris" style="grid-template-columns:140px 1fr" v-click>
<span class="label-kolom">sehari-hari</span>
<span><span class="nama">Memakai AI untuk mengajar dan membuat aplikasi</span><br><span class="ket">termasuk agen AI yang menulis kode, yang akan saya demokan hari ini</span></span>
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
bagian: Sesi 1 · Pengenalan AI
---

<Benda3D nama="chat-text" gerak="melayang" :ukuran="200" class="absolute" style="right:120px;top:300px" />

<div style="max-width:1000px">
<p class="label-kolom">angkat tangan</p>

# Minggu ini, Bapak/Ibu memakai AI <span class="biru">untuk apa?</span>

<div style="margin-top:34px;font-size:24px;display:grid;grid-template-columns:1fr 1fr;column-gap:56px">

- Membuat soal atau kuis
- Menyusun modul ajar
- Mencari ide atau materi
- Mengoreksi atau memberi nilai
- Membuat gambar atau media
- Belum pernah sama sekali

</div>
</div>

<!--
2 menit. Hitung kasar per butir. Hampir pasti yang terbanyak: membuat soal & modul ajar.
Catat: sebagian besar pemakaian masih "bertanya" — nanti jadi anak tangga 01.
-->

---
bagian: Sesi 1 · Otak AI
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
bagian: Sesi 1 · Otak AI
---

# AI dilatih seperti siswa yang ujian pilihan ganda: <span class="biru">menebak lebih untung daripada diam</span>

<div class="grid gap-12" style="grid-template-columns: 1.25fr 1fr; margin-top:30px">
<div>
<p class="redup" style="font-size:16px;margin-bottom:14px">Tes SimpleQA, pertanyaan fakta singkat:</p>
<TahuTidakTahu />
<p style="font-size:17px;margin-top:6px">Kalau yang dihitung hanya jawaban benar, model pertama terlihat lebih pintar. <b>Salahnya hampir tiga kali lipat.</b></p>
</div>
<div style="padding-top:34px">
<p class="label-kolom">artinya untuk guru</p>

- Ujian tanpa pengurangan nilai mendorong siswa **menebak**. Pelatihan AI juga begitu.
- Model yang lebih baru mulai **berani bilang “tidak tahu”**, tapi belum selalu.
- Pakai AI untuk hal yang **bisa Bapak/Ibu periksa sendiri**.

</div>
</div>

<p class="sumber">Sumber: OpenAI, “Why language models hallucinate” (Sep 2025), data SimpleQA dari GPT-5 system card; “tidak menjawab” = 100% − benar − salah.</p>

<!--
Analogi ini biasanya langsung kena di guru: kalau salah tidak dikurangi nilainya, menebak selalu lebih untung.
Riset OpenAI menyimpulkan halusinasi muncul karena pelatihan dan penilaian model memberi nilai untuk menebak.
-->

---
bagian: Sesi 1 · Tangga pemakaian AI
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
bagian: Sesi 1 · Anak tangga 02
---

# Hasil AI hanya sebaik <span class="biru">konteks yang kita berikan</span>

<div class="grid gap-10" style="grid-template-columns: 1fr 1.35fr; margin-top:30px; align-items:start">
<div>
<p class="label-kolom">yang biasa kita ketik</p>
<p class="prompt" style="margin-top:10px">Buatkan soal tentang ekosistem.</p>
<p class="redup" style="font-size:18px;margin-top:16px">AI tidak tahu kelas berapa, berapa soal, tingkat kesulitan, apalagi kondisi siswa. Ia mengisi kekosongan itu dengan <b>tebakan rata-rata</b>.</p>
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
bagian: Sesi 1 · Anak tangga 03
---

# Dari satu paragraf, <span class="biru">jadi media yang bisa dipakai siswa</span>

<div class="grid gap-10" style="grid-template-columns: 1.35fr 1fr; margin-top:26px; align-items:start">
<Tangkapan video="/demo-canvas.mp4" src="/demo-canvas.jpg" label="Rekaman cadangan — Gemini Canvas membuat simulasi gerak parabola" :tinggi="400" pas="contain" />
<div>
<p class="label-kolom">yang terjadi</p>

- Guru menulis permintaan dalam **bahasa biasa**
- AI membuat halaman interaktif: tombol, geseran, grafik
- Guru mencoba, lalu minta perbaikan: **“angkanya terlalu kecil di HP”**
- Hasilnya dibagikan lewat **tautan**, dibuka siswa di HP

<p class="redup" style="font-size:17px;margin-top:18px">Alat serupa: Claude Artifacts, ChatGPT Canvas. Tidak perlu bisa menulis kode.</p>
</div>
</div>

<!--
DEMO 3–4 menit. Siapkan rekaman cadangan kalau Wi-Fi bermasalah.
Prompt demo ada di LEMBAR-PRAKTIK.md (bagian Demo).
Ini anak tangga yang kita praktikkan siang nanti.
-->

---
bagian: Sesi 1 · Anak tangga 04
---

# Agen AI bekerja beberapa langkah sendiri: <span class="biru">menulis, menjalankan, memperbaiki</span>

<div class="grid gap-10" style="grid-template-columns: 1.35fr 1fr; margin-top:26px; align-items:start">
<div class="demo" style="height:400px">
<Benda3D nama="setting" :ukuran="130" gerak="putar" />
<b>Demo langsung · Claude Code / Antigravity / Codex</b>
<span>“Buat aplikasi kuis kelas dengan papan skor …”</span>
<span>cadangan: rekaman → public/demo-agen.mp4</span>
</div>
<div>
<p class="label-kolom">bedanya dengan anak tangga 03</p>

- Bisa membuat **aplikasi utuh** dengan banyak berkas
- Mencoba menjalankan hasilnya, **membaca error-nya sendiri**, lalu memperbaiki
- Butuh **instalasi** di komputer dan umumnya **berlangganan**

<p class="redup" style="font-size:17px;margin-top:18px">Cocok untuk guru Informatika, atau proyek siswa yang membuat aplikasi.</p>
</div>
</div>

<!--
DEMO 5–6 menit. Jangan terlalu teknis: tunjukkan perintah dalam bahasa Indonesia → agen membuat rencana → menulis berkas → membuka hasilnya.
Pesan: ini bukan untuk semua guru hari ini, tapi menunjukkan arah. Siswa kelas XI–XII sudah bisa memakainya di proyek Informatika/KKA.
-->

---
bagian: Sesi 1 · Batas
---

# Satu hal yang tidak boleh diserahkan ke AI: <span class="biru">data pribadi siswa</span>

<div class="grid gap-12" style="grid-template-columns: 1fr 1fr; margin-top:34px">
<div>
<p class="label-kolom merah">jangan dimasukkan</p>

- Nama siswa bersama nilai atau catatan perilaku
- NIK, NISN, alamat, nomor HP orang tua
- Foto wajah siswa
- Catatan BK dan kondisi keluarga

</div>
<div>
<p class="label-kolom">gantinya</p>

- Pakai **“Siswa A, Siswa B”** atau nomor absen
- Kirim **ringkasan**: “8 dari 32 siswa belum tuntas di KD ini”
- Untuk menilai karya, **hapus nama** dari berkas
- Pakai akun sekolah bila ada, bukan akun pribadi

</div>
</div>

<Benda3D nama="lock" gerak="berayun" :ukuran="130" class="absolute" style="right:90px;bottom:70px" />

<p class="sumber">Rujukan: UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi; data anak termasuk data pribadi yang bersifat spesifik.</p>

<!--
Pertanyaan pancingan: "Siapa yang pernah menempel daftar nilai lengkap dengan nama ke ChatGPT?"
Bukan untuk menakuti — cukup kebiasaan: anonimkan dulu, baru tempel.
-->

---
bagian: Sesi 1 · Contoh di sekolah
---

# Sekolah yang memakai AI perlu <span class="biru">aturan tertulis dan catatan pemakaian</span>

<div class="grid gap-10" style="grid-template-columns: 1.1fr 1fr; margin-top:26px">
<Tangkapan src="/gurupintar-admin.jpg" video="/gurupintar-admin.mp4" label="Panel admin GuruPintar — tab Prompt AI" :tinggi="380" :zoom="1.38" />
<div>

- Setiap fitur AI punya **perintah tertulis** yang bisa dibaca dan diubah
- Untuk menilai, AI diatur **kaku dan konsisten**. Untuk membuat draf pesan, lebih luwes
- Setiap pemakaian AI **tercatat** per akun guru
- Nilai akhir **tetap di tangan guru**: hasil AI ditinjau dan bisa diedit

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
bagian: Sesi 1 · Penutup
---

<div class="flex items-center gap-10" style="max-width:1080px">
<Benda3D nama="clock" gerak="putar" :ukuran="170" />
<div>

# Kalau jawaban bisa dibuat AI dalam sepuluh detik, <span class="biru">apa yang sebenarnya kita nilai?</span>

<p class="redup" style="font-size:22px;margin-top:26px;max-width:860px">Kita jawab di Sesi 3. Sebelumnya, Sesi 2 membahas bagaimana anak belajar, termasuk apa yang terjadi kalau proses berpikirnya diserahkan ke mesin.</p>
</div>
</div>

<!--
Jembatan ke Sesi 2 (Psikologi Anak). Q&A sesi 1 & 2 digabung setelah sesi 2.
Pertanyaan cadangan untuk Q&A: "Bagaimana kalau siswa tetap menyalin dari AI?" → jawabannya di Sesi 3 (desain tugas).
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
Kembali ke pertanyaan penutup Sesi 1. Satu kalimat jawaban, lalu kita bongkar.
-->

---
bagian: Sesi 3 · Yang bergeser
---

# Tugas yang mudah disalin dari AI <span class="biru">perlu diubah bentuknya</span>

<div class="dua-arah">
<div v-click><span class="dulu">Esai dikerjakan di rumah, dinilai hasil akhirnya</span><span class="panah-teks" /><span class="kini">Esai ditulis bertahap, ada draf dan umpan balik di kelas</span></div>
<div v-click><span class="dulu">Soal yang jawabannya ada di buku atau internet</span><span class="panah-teks" /><span class="kini">Pertanyaan tentang lingkungan sekolah dan kota sendiri</span></div>
<div v-click><span class="dulu">Laporan akhir dikumpulkan ke guru</span><span class="panah-teks" /><span class="kini">Karya dipamerkan dan dipertanggungjawabkan di depan orang lain</span></div>
<div v-click><span class="dulu">AI dilarang, tapi tetap dipakai diam-diam</span><span class="panah-teks" /><span class="kini">Aturan AI ditulis per tahap, pemakaiannya diceritakan siswa</span></div>
</div>

<!--
Keempat perubahan ini adalah ciri PjBL. Jadi PjBL bukan metode baru yang menambah beban — ia jawaban yang paling masuk akal untuk era AI.
-->

---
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
<span class="nama">Seberapa panas halaman sekolah kita di siang hari, dan bagaimana menurunkannya?</span>
<span class="ket">ukur suhu sendiri → simulasi peneduh yang dibuat dengan AI</span>
</div>
<div class="baris" style="grid-template-columns:200px 1fr 330px" v-click>
<span class="label-kolom">ekonomi · matematika</span>
<span class="nama">Berapa sebenarnya uang jajan satu kelas dalam sebulan, dan ke mana perginya?</span>
<span class="ket">survei kelas → kalkulator anggaran interaktif</span>
</div>
<div class="baris" style="grid-template-columns:200px 1fr 330px" v-click>
<span class="label-kolom">bahasa</span>
<span class="nama">Bagaimana mengenalkan kuliner Balikpapan ke pendatang baru di Kaltim?</span>
<span class="ket">wawancara penjual → buku saku digital dwibahasa</span>
</div>
<div class="baris" style="grid-template-columns:200px 1fr 330px" v-click>
<span class="label-kolom">sejarah · agama · ppkn</span>
<span class="nama">Cerita apa dari orang tua di sekitar kita yang belum pernah tercatat?</span>
<span class="ket">wawancara → arsip cerita dan peta digital</span>
</div>
</div>

<!--
Semua contoh punya data yang hanya bisa diambil siswa sendiri (suhu, survei, wawancara) — AI tidak punya datanya.
AI dipakai di bagian membuat produk. Minta peserta memikirkan versi untuk mapelnya; ini bahan praktik.
SMP juga bisa: pertanyaannya sama, cakupannya diperkecil.
-->

---
bagian: Sesi 3 · Penilaian
---

# Yang dinilai bukan hanya karya akhir, <span class="biru">tapi jejak belajarnya</span>

<div style="margin-top:30px">
<div class="baris" style="grid-template-columns:64px 300px 1fr;border-top:none" v-click>
<span class="no">01</span><span class="nama">Catatan mingguan</span><span class="ket">Apa yang dikerjakan, apa yang macet, apa rencana minggu depan. Pendek saja.</span>
</div>
<div class="baris" style="grid-template-columns:64px 300px 1fr" v-click>
<span class="no">02</span><span class="nama">Versi karya</span><span class="ket">Draf 1, 2, 3, lalu final. Perubahannya menunjukkan proses belajar.</span>
</div>
<div class="baris" style="grid-template-columns:64px 300px 1fr" v-click>
<span class="no">03</span><span class="nama">Lembar jejak AI</span><span class="ket">Perintah penting yang dipakai, apa jawaban AI, dan apa yang diubah siswa dari jawaban itu.</span>
</div>
<div class="baris" style="grid-template-columns:64px 300px 1fr" v-click>
<span class="no">04</span><span class="nama">Presentasi &amp; tanya jawab</span><span class="ket">Siswa yang benar-benar mengerjakan bisa menjelaskan “kenapa begini”.</span>
</div>
</div>

<!--
Lembar jejak AI = cara paling sederhana membuat pemakaian AI terlihat, bukan disembunyikan.
Siswa yang jujur menulis jejak AI tidak dihukum; yang dinilai adalah penilaian kritisnya terhadap jawaban AI.
-->

---
bagian: Sesi 3 · Kurikulum
---

# PjBL sejalan dengan <span class="biru">arah kurikulum sekarang</span>

<div class="grid gap-12" style="grid-template-columns: repeat(3, 1fr); margin-top:40px">
<div v-click>
<p class="label-kolom">pembelajaran mendalam</p>
<p style="font-size:22px;font-weight:700;margin-top:8px;line-height:1.3">Berkesadaran, bermakna, menggembirakan</p>
<p class="redup" style="font-size:18px;margin-top:8px">Proyek yang autentik membuat belajar bermakna, bukan sekadar hafalan.</p>
</div>
<div v-click>
<p class="label-kolom">kokurikuler</p>
<p style="font-size:22px;font-weight:700;margin-top:8px;line-height:1.3">Kegiatan lintas mapel berbasis proyek</p>
<p class="redup" style="font-size:18px;margin-top:8px">Rancangan siang ini bisa menjadi bahan kegiatan kokurikuler.</p>
</div>
<div v-click>
<p class="label-kolom">koding &amp; kecerdasan artifisial</p>
<p style="font-size:22px;font-weight:700;margin-top:8px;line-height:1.3">Mata pelajaran pilihan baru</p>
<p class="redup" style="font-size:18px;margin-top:8px">Siswa diajak memahami dan memakai AI secara bertanggung jawab, bukan sekadar memakainya.</p>
</div>
</div>

<p class="sumber">Rujukan: Permendikdasmen No. 13 Tahun 2025 (perubahan Permendikbudristek No. 12 Tahun 2024 tentang Kurikulum) — cek ulang sebelum acara.</p>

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
<Benda3D nama="rocket" gerak="melayang" :ukuran="170" />
<div>
<p class="label-kolom">11.30 · praktik</p>

# Satu jam ke depan: <span class="biru">satu rancangan proyek, satu media interaktif</span>

<p class="redup" style="font-size:22px;margin-top:22px">Siapkan laptop atau HP, buka <b>gemini.google.com</b> atau <b>claude.ai</b>, dan masuk dengan akun Google.</p>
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
<p style="margin:0;font-size:19px"><span class="label-kolom">dikumpulkan</span><br>Rancangan proyek satu halaman + tautan media interaktif.</p>
<p style="margin:0;font-size:19px"><span class="label-kolom">templat perintah</span><br>Tidak perlu mengetik ulang dari slide: semuanya ada di lembar praktik.</p>
</div>

<!--
Tautan/QR lembar praktik: TODO (bisa dari LEMBAR-PRAKTIK.md dijadikan halaman).
-->

---
bagian: Praktik · Langkah 1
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

- Isi bagian **biru** sesuai mapel Bapak/Ibu
- Kalau usulannya kurang cocok: **“usulkan 5 lagi, lebih dekat ke lingkungan sekolah”**
- Pilih satu, atau gabungkan dua

</div>
</div>

<!--
± 10 menit. Keliling ke kelompok; bantu yang usulannya terlalu umum.
-->

---
bagian: Praktik · Langkah 2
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

- Apakah produknya **bisa dikerjakan** dengan fasilitas sekolah?
- Apakah rubrik menilai **proses**, bukan hanya hasil?
- Apakah ada tahap yang **tanpa AI** sama sekali?

</div>
</div>

<!--
± 10 menit. Salin hasilnya ke Google Docs kelompok — ini yang dipresentasikan.
-->

---
bagian: Praktik · Langkah 3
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

<p style="font-size:19px;margin-top:8px">Ini elemen <b>kritik &amp; revisi</b> dari tujuh elemen tadi, dipraktikkan guru lebih dulu.</p>
<p class="redup" style="font-size:18px;margin-top:14px">Cara yang sama bisa dipakai siswa: minta AI jadi juri sebelum karya dipamerkan.</p>
<Benda3D nama="zoom" gerak="berayun" :ukuran="110" style="margin-top:18px" />

</div>
</div>

<!--
± 10 menit. Ini biasanya bagian yang paling disukai peserta — jawabannya sering lucu dan tepat sasaran.
-->

---
bagian: Praktik · Langkah 4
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

- **Gemini:** pilih **Canvas** sebelum mengirim
- **Claude:** hasilnya muncul di panel kanan
- Coba langsung, lalu **minta perbaikan satu per satu**
- Bagikan lewat tombol **Share / Publish**

</div>
</div>

<!--
± 20 menit. Ini anak tangga 03. Kelompok yang cepat: tambahkan fitur kedua, atau buat versi untuk siswa SMP.
-->

---
bagian: Praktik · Kalau macet
---

# Kalau hasilnya belum sesuai, <span class="biru">jelaskan apa yang terlihat</span>

<Benda3D nama="tool" gerak="putar" :ukuran="96" class="absolute" style="right:80px;bottom:64px" />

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

<p style="margin-top:26px;font-size:20px;padding-right:120px"><b>Satu perbaikan per pesan.</b> <span class="redup">Kalau semua diminta sekaligus, AI sering merusak bagian yang sudah benar.</span></p>

<!--
Baris terakhir penting: guru adalah pemilik konsep. AI salah konsep → guru yang membetulkan. Ini peran yang tidak tergantikan.
-->

---
bagian: Presentasi · 13.15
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
<div class="baris" style="grid-template-columns:120px 1fr;border-top:none"><span class="nama aksen" style="font-size:21px">Suka</span><span class="ket">Satu hal yang ingin saya tiru.</span></div>
<div class="baris" style="grid-template-columns:120px 1fr"><span class="nama aksen" style="font-size:21px">Tanya</span><span class="ket">Satu hal yang belum jelas.</span></div>
<div class="baris" style="grid-template-columns:120px 1fr"><span class="nama aksen" style="font-size:21px">Usul</span><span class="ket">Satu saran perbaikan.</span></div>
<Benda3D nama="megaphone" gerak="putar" :ukuran="120" style="margin-top:20px" />
</div>
</div>

<!--
Protokol umpan balik yang sama bisa dipakai guru di kelas saat siswa memamerkan proyek (elemen kritik & revisi + produk publik).
Jaga waktu: 35 menit, kemungkinan 6–8 kelompok.
-->

---
bagian: Penutup
---

# Mulai dari <span class="biru">satu proyek, satu kelas, satu semester</span>

<div class="grid gap-14" style="grid-template-columns: 1.3fr 1fr; margin-top:34px">
<div>
<p class="label-kolom">refleksi sebelum pulang</p>
<div class="baris" style="grid-template-columns:54px 1fr;border-top:none"><span class="no">01</span><span class="ket" style="color:#10131a;font-size:20px">Anak tangga AI mana yang akan saya coba minggu depan?</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">02</span><span class="ket" style="color:#10131a;font-size:20px">Tugas mana di kelas saya yang paling mudah disalin dari AI?</span></div>
<div class="baris" style="grid-template-columns:54px 1fr"><span class="no">03</span><span class="ket" style="color:#10131a;font-size:20px">Kapan proyek yang dirancang hari ini akan saya jalankan?</span></div>
</div>
<div>
<p class="label-kolom">kontak</p>
<p style="margin-top:6px">aidil@lecturer.itk.ac.id</p>
<Benda3D nama="flag" gerak="berayun" :ukuran="110" style="margin:4px 0 6px" />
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
- Objek 3D: 3dicons.co oleh Vijay Verma (CC0).

</div>

<p class="sumber">DRAF — nomor regulasi dan nama produk AI dicek ulang sebelum acara.</p>

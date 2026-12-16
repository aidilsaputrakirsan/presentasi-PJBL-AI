# Sumber tunggal soal pra & pasca. Jalankan: python3 kuis/buat_kuis.py
# Menghasilkan kuis-pra.md/.xlsx dan kuis-pasca.md/.xlsx (format impor Wayground).
import openpyxl, os
D = os.path.dirname(os.path.abspath(__file__))

# (label, tipe, waktu, teks, opsi, kunci[1-based list], penjelasan, rujukan)
S = [
("S2","Multiple Choice",45,"ChatGPT, Gemini, dan Claude menghasilkan jawaban dengan cara…",
 ["Mencari jawaban di internet secara langsung setiap kali ditanya","Menebak kata berikutnya yang paling mungkin berdasarkan pola dari data latih","Mengambil jawaban dari database fakta yang sudah diperiksa manusia","Memahami pertanyaan seperti manusia, lalu menalar jawabannya"],[2],
 "Model bahasa menebak kata berikutnya yang paling mungkin. Karena itu jawabannya bisa terdengar yakin padahal keliru.","slide 5"),
("S2","Multiple Choice",60,"Siswa mengumpulkan laporan berisi kalimat: \"Menurut penelitian, PjBL menaikkan nilai 23%\" yang ia dapat dari AI, tanpa sumber. Sikap guru yang PALING tepat adalah…",
 ["Menerima, karena AI dilatih dari banyak sumber yang terpercaya","Melarang siswa memakai AI untuk tugas apa pun","Meminta siswa menunjukkan sumber aslinya, karena AI bisa mengarang angka","Mengganti angkanya dengan angka dari AI lain sebagai pembanding"],[3],
 "AI bisa berhalusinasi: mengarang angka dan sumber yang terdengar meyakinkan. Kebiasaan yang perlu dibangun: \"sumbernya mana?\"","slide 5–6"),
("S2","Multiple Choice",60,"Dalam tes 100 pertanyaan fakta, AI A menjawab hampir semuanya (24 benar, 75 salah), sedangkan AI B sering bilang \"tidak tahu\" (22 benar, 26 salah). Kesimpulan yang PALING tepat adalah…",
 ["AI A lebih baik karena jawaban benarnya lebih banyak","AI B lebih bisa dipercaya karena jauh lebih jarang salah","Keduanya sama saja karena jawaban benarnya hampir sama","AI B lebih buruk karena terlalu sering tidak menjawab"],[2],
 "Benarnya hampir sama, tetapi AI A salah 75 kali. Menebak membuat AI terlihat pintar, padahal lebih sering salah. (OpenAI, Sep 2025, SimpleQA)","slide 6"),
("S2","Multiple Choice",60,"Guru mengetik \"Buatkan soal tentang ekosistem\" dan hasilnya terlalu umum. Perbaikan yang PALING berpengaruh adalah…",
 ["Mengulang perintah yang sama sampai hasilnya berbeda","Menambahkan konteks: kelas, kondisi siswa, jumlah dan bentuk soal, serta batasan","Berpindah ke aplikasi AI lain yang lebih baru","Menulis perintah dalam bahasa Inggris agar lebih dipahami AI"],[2],
 "Hasil AI hanya sebaik konteks yang diberikan: peran, konteks kelas, tugas, format, dan batasan.","slide 8"),
("S2","Multiple Choice",45,"Guru meminta AI membuatkan simulasi gerak parabola yang bisa langsung dibuka siswa di HP. Ini termasuk anak tangga pemakaian AI yang mana?",
 ["01 Bertanya","02 Memberi konteks","03 Membuat","04 Mendelegasikan"],[3],
 "Anak tangga 03: hasilnya bukan teks, tetapi media interaktif (Gemini Canvas, Claude Artifacts, ChatGPT Canvas).","slide 7, 9"),
("S2","Multiple Choice",60,"Yang membedakan agen AI (Claude Code, Antigravity, Codex) dari chatbot biasa adalah…",
 ["Agen AI selalu gratis dan tidak perlu instalasi","Agen AI bisa membuat rencana, menulis banyak berkas, menjalankan hasilnya, dan memperbaiki error sendiri","Agen AI tidak pernah salah karena memeriksa ke internet","Agen AI hanya bisa dipakai oleh guru Informatika"],[2],
 "Agen bekerja beberapa langkah sendiri. Kekurangannya: perlu instalasi dan umumnya berlangganan.","slide 10"),
("S2","Checkbox",90,"Pilih SEMUA data yang TIDAK boleh dimasukkan ke layanan AI umum.",
 ["Daftar nama siswa beserta nilainya","NISN dan nomor HP orang tua","Catatan BK tentang kondisi keluarga siswa","Ringkasan \"8 dari 32 siswa belum tuntas\"","Teks materi dari buku pelajaran"],[1,2,3],
 "Data anak termasuk data pribadi spesifik (UU No. 27/2022). Ringkasan angka tanpa identitas dan materi buku boleh.","slide 11"),
("S2","Multiple Choice",60,"Sekolah ingin mulai memakai AI secara bertanggung jawab. Langkah awal yang PALING tepat adalah…",
 ["Membeli aplikasi AI khusus untuk seluruh guru","Melarang AI sampai ada aturan dari dinas","Menulis aturan pemakaian AI dan membiasakan mencatat pemakaiannya","Membebaskan guru memakai AI apa saja tanpa aturan"],[3],
 "Cukup aturan tertulis (boleh untuk apa, tidak untuk apa) dan kebiasaan mencatat. Nilai akhir tetap di tangan guru.","slide 12"),
("S3","Multiple Choice",60,"Tugas mana yang PALING sulit diselesaikan hanya dengan menyalin jawaban AI?",
 ["Esai \"Dampak pemanasan global\" yang dikerjakan di rumah","Ringkasan bab 4 buku paket","Mengukur suhu halaman sekolah, lalu mempresentasikan usulan peneduh di depan warga sekolah","Menjawab 10 soal pilihan ganda tentang ekosistem"],[3],
 "Data yang diambil siswa sendiri, konteks lokal, dan produk yang dipertanggungjawabkan di depan publik tidak ada di dalam AI.","slide 15, 19"),
("S3","Checkbox",90,"Menurut Gold Standard PBL, pilih SEMUA elemen yang PALING sulit diserahkan ke AI.",
 ["Refleksi","Kritik & revisi","Produk publik","Membuat ringkasan materi","Menyusun daftar pustaka"],[1,2,3],
 "Bobot nilai di refleksi, kritik & revisi, dan produk publik membuat menyalin AI tidak lagi menguntungkan. (PBLWorks)","slide 16"),
("S3","Multiple Choice",60,"Dalam sintaks PjBL, langkah \"menentukan pertanyaan mendasar\". Pemakaian AI yang PALING tepat adalah…",
 ["AI langsung memilihkan satu pertanyaan terbaik untuk kelas","Guru memakai AI untuk mengusulkan calon pertanyaan, lalu guru memilih yang relevan dengan kelasnya","Siswa memakai AI untuk menjawab pertanyaan pemantik","AI tidak boleh dipakai sama sekali di langkah ini"],[2],
 "AI mengusulkan, manusia memutuskan. Pertanyaan terbaik lahir dari keresahan dan konteks kelas sendiri.","slide 17"),
("S3","Multiple Choice",60,"Pada AI Assessment Scale (AIAS), refleksi pribadi siswa di akhir proyek PALING cocok memakai tingkat…",
 ["1 — Tanpa AI","3 — Berkolaborasi dengan AI","4 — AI penuh","5 — Eksplorasi AI"],[1],
 "Refleksi adalah suara siswa sendiri. Satu proyek memakai tingkat berbeda per tahap. (Perkins dkk., 2024)","slide 18"),
("S3","Multiple Choice",60,"Agar pemakaian AI oleh siswa terlihat dan bisa dinilai, alat yang dianjurkan adalah…",
 ["Aplikasi pendeteksi tulisan AI","Lembar jejak AI: perintah yang dipakai, jawaban AI, dan apa yang diubah siswa","Larangan membawa HP ke kelas","Ujian tertulis di akhir proyek saja"],[2],
 "Lembar jejak AI membuat pemakaian AI terbuka; yang dinilai adalah penilaian kritis siswa terhadap jawaban AI.","slide 20"),
("PR","Multiple Choice",60,"Media interaktif buatan AI tampil berantakan di HP dan rumusnya ada yang keliru. Cara meminta perbaikan yang PALING tepat adalah…",
 ["Meminta semua perbaikan dalam satu pesan panjang","Membuat ulang dari awal dengan perintah yang sama","Meminta satu perbaikan per pesan dan menjelaskan apa yang terlihat","Menyerah dan memakai media buatan orang lain"],[3],
 "Kalau semua diminta sekaligus, AI sering merusak bagian yang sudah benar. Untuk salah konsep, guru yang menuliskan rumus yang benar.","slide 28"),
("PR","Multiple Choice",45,"Pada format umpan balik presentasi kelompok, \"Suka – Tanya – Usul\", bagian USUL berisi…",
 ["Satu hal yang ingin ditiru","Satu hal yang belum jelas","Satu saran perbaikan","Nilai untuk kelompok tersebut"],[3],
 "Suka = ingin ditiru, Tanya = belum jelas, Usul = satu saran perbaikan.","slide 29"),
]

def tulis(nama, judul, catatan, pakai_pembahasan):
    wb = openpyxl.Workbook(); ws = wb.active
    ws.append(['Question Text','Question Type','Option 1','Option 2','Option 3','Option 4','Option 5','Correct Answer','Time in seconds','Image Link','Answer explanation'])
    md = [f"# {judul} (Wayground)\n", catatan, ""]
    for i,(lab,tipe,dt,teks,ops,kunci,jelas,ruj) in enumerate(S,1):
        o = ops + [None]*(5-len(ops))
        ws.append([f"[{lab}] {teks}", tipe, *o, ",".join(map(str,kunci)) if tipe=="Checkbox" else kunci[0], dt, None, jelas if pakai_pembahasan else None])
        md.append(f"**{i}. [{tipe}, {dt} dtk]** [{lab}] {teks}  ")
        for j,op in enumerate(ops,1): md.append(f"- {'abcde'[j-1]}. {op}{' ✅' if j in kunci else ''}")
        md.append(f"\n> {jelas} *(Rujukan: {ruj})*\n")
    for c,w in zip('ABCDEFGHIJK',[70,16,40,40,40,40,40,14,10,10,60]): ws.column_dimensions[c].width=w
    wb.save(os.path.join(D,nama+'.xlsx'))
    open(os.path.join(D,nama+'.md'),'w').write("\n".join(md))

dasar = ("**Format:** live, 15 soal (13 pilihan ganda, 2 checkbox), dinilai otomatis, ±13 menit. "
         "Label: [S2] Sesi 2 AI · [S3] Sesi 3 PjBL · [PR] praktik & presentasi. "
         "Soal pra dan pasca SAMA agar peningkatannya bisa dibandingkan (Wayground mengacak urutan soal & opsi).")
tulis('kuis-pra','Kuis Pra — AI & PjBL di Kelas', dasar+"\n**Kapan:** 09.15–09.30 (akhir Q&A Sesi 1, sebelum Sesi 2). **Impor:** [kuis-pra.xlsx](kuis-pra.xlsx) — kolom pembahasan sengaja KOSONG agar jawaban tidak bocor sebelum materi.", False)
tulis('kuis-pasca','Kuis Pasca — AI & PjBL di Kelas', dasar+"\n**Kapan:** 11.50–12.00, di akhir presentasi & refleksi. **Impor:** [kuis-pasca.xlsx](kuis-pasca.xlsx) — dengan pembahasan.\n\nBahas hasil: bandingkan rata-rata pra vs pasca dan soal dengan kenaikan terbesar/terkecil.", True)
print('ok', len(S))

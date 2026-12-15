<script setup>
// Tujuh elemen desain proyek "Gold Standard PBL" (PBLWorks) mengelilingi tujuan belajar.
// Per klik (`clicks: 8`): 1–7 = elemen ke-n aktif + panel "kenapa makin penting di era AI" ·
// 8 = tiga elemen yang paling sulit diserahkan ke AI disorot.
// Ekspor: semua elemen + daftar ringkas.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const cetak = computed(() => isPrintMode.value)
const k = computed(() => (cetak.value ? 99 : $clicks.value))
const aktif = computed(() => (k.value >= 8 ? 0 : k.value))

const elemen = [
  { nama: 'Pertanyaan menantang', isi: 'Berangkat dari masalah yang sulit dan bermakna.', ai: 'Tidak selesai dengan sekali ketik ke AI.' },
  { nama: 'Penyelidikan berkelanjutan', isi: 'Bertanya dan menguji selama berminggu-minggu.', ai: 'Jejak belajarnya terlihat dan bisa dinilai.' },
  { nama: 'Autentik', isi: 'Konteks dan dampaknya nyata.', ai: 'Data sekolah dan kota sendiri tidak ada di AI.' },
  { nama: 'Suara & pilihan siswa', isi: 'Siswa ikut menentukan jalan dan produknya.', ai: 'AI memberi pilihan, siswa yang memutuskan.' },
  { nama: 'Refleksi', isi: 'Merenungkan apa dan bagaimana belajar.', ai: 'Paling tidak bisa didelegasikan ke AI.', inti: true },
  { nama: 'Kritik & revisi', isi: 'Diberi umpan balik, diperbaiki, berulang.', ai: 'AI pengkritik pertama, lalu teman dan guru.', inti: true },
  { nama: 'Produk publik', isi: 'Dipamerkan ke orang di luar kelas.', ai: 'Siswa harus bisa menjelaskan karyanya.', inti: true },
]

const S = 400, C = S / 2, R = 140
const pos = elemen.map((_, i) => {
  const s = -Math.PI / 2 + (i * 2 * Math.PI) / elemen.length
  return { x: C + R * Math.cos(s), y: C + R * Math.sin(s), kanan: Math.cos(s) > 0.15, kiri: Math.cos(s) < -0.15 }
})
const sorot = (i) => (k.value >= 8 ? elemen[i].inti : aktif.value === i + 1)
</script>

<template>
  <div class="roda">
    <svg :width="S + 290" :height="S" :viewBox="`-145 0 ${S + 290} ${S}`" fill="none" aria-hidden="true">
      <circle :cx="C" :cy="C" :r="R" stroke="#e1e4ea" stroke-width="2" />
      <line v-for="(e, i) in elemen" :key="'g' + i" :x1="C" :y1="C" :x2="pos[i].x" :y2="pos[i].y" :stroke="sorot(i) ? '#1f62d6' : '#eceff3'" stroke-width="2" class="ubah" />
      <circle :cx="C" :cy="C" r="56" fill="#fff" stroke="#cbd0d9" stroke-width="1.5" />
      <text :x="C" :y="C - 4" text-anchor="middle" fill="#10131a" style="font-size:15px;font-weight:800;font-family:'Plus Jakarta Sans'">tujuan</text>
      <text :x="C" :y="C + 16" text-anchor="middle" fill="#10131a" style="font-size:15px;font-weight:800;font-family:'Plus Jakarta Sans'">belajar</text>
      <g v-for="(e, i) in elemen" :key="e.nama">
        <circle :cx="pos[i].x" :cy="pos[i].y" :r="sorot(i) ? 15 : 11"
                :fill="sorot(i) ? '#1f62d6' : k > i ? '#0b7a6e' : '#fff'"
                :stroke="sorot(i) ? '#1f62d6' : k > i ? '#0b7a6e' : '#cbd0d9'" stroke-width="2" class="ubah" />
        <text :x="pos[i].x + (pos[i].kanan ? 24 : pos[i].kiri ? -24 : 0)" :y="pos[i].y + (pos[i].kanan || pos[i].kiri ? 5 : -24)"
              :text-anchor="pos[i].kanan ? 'start' : pos[i].kiri ? 'end' : 'middle'"
              :fill="sorot(i) ? '#1f62d6' : k > i ? '#10131a' : '#7b8190'"
              style="font-size:15px;font-weight:700;font-family:'Plus Jakarta Sans'" class="ubah">{{ e.nama }}</text>
      </g>
    </svg>

    <div v-if="!cetak" class="panel">
      <Transition name="ganti" mode="out-in">
        <div v-if="k >= 8" key="akhir">
          <p class="label">yang paling sulit diserahkan ke AI</p>
          <p class="judul">Refleksi, kritik &amp; revisi, dan produk publik.</p>
          <p class="ai">Rancang proyek supaya nilai terbesar ada di tiga bagian ini, bukan di laporan akhir yang bisa disalin.</p>
        </div>
        <div v-else-if="aktif > 0" :key="aktif">
          <p class="label">{{ String(aktif).padStart(2, '0') }} / 07</p>
          <p class="judul">{{ elemen[aktif - 1].nama }}</p>
          <p class="isi">{{ elemen[aktif - 1].isi }}</p>
          <p class="ai"><span class="mono">di era AI →</span> {{ elemen[aktif - 1].ai }}</p>
        </div>
        <div v-else key="awal">
          <p class="label">gold standard PBL</p>
          <p class="judul redup">Tujuh elemen, satu pusat: <span class="biru">tujuan belajar</span>.</p>
          <p class="isi">Proyek bukan kegiatan tambahan di akhir bab. Proyek adalah cara siswa mencapai tujuan belajar itu.</p>
        </div>
      </Transition>
    </div>
    <div v-else class="ringkas">
      <div v-for="(e, i) in elemen" :key="e.nama"><span class="no">0{{ i + 1 }}</span><span><b>{{ e.nama }}</b> · {{ e.ai }}</span></div>
    </div>
  </div>
</template>

<style scoped>
p { margin: 0; }
.roda { display: grid; grid-template-columns: 690px 1fr; gap: 20px; align-items: center; }
.ubah { transition: all .35s ease; }
.panel { min-height: 280px; }
.label { font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #0b7a6e; margin-bottom: 12px !important; }
.judul { font-weight: 800; font-size: 30px; line-height: 1.12; letter-spacing: -0.025em; color: #10131a; }
.judul.redup { color: #10131a; }
.biru { color: #1f62d6; }
.isi { font-size: 20px; line-height: 1.45; color: #4a5160; margin-top: 16px !important; }
.ai { font-size: 21px; line-height: 1.4; color: #10131a; font-weight: 600; margin-top: 18px !important; padding-top: 16px !important; border-top: 1px solid #e1e4ea; }
.mono { font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #1f62d6; font-weight: 500; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(12px); }
.ganti-leave-to { opacity: 0; transform: translateY(-8px); }
.ringkas > div { display: grid; grid-template-columns: 28px 1fr; gap: 10px; padding: 6px 0; border-bottom: 1px solid #e1e4ea; font-size: 14px; align-items: baseline; }
.ringkas .no { font-family: 'JetBrains Mono', monospace; color: #0b7a6e; font-size: 13px; }
.ringkas span:last-child { color: #4a5160; }
@media (prefers-reduced-motion: reduce) { .ubah, .ganti-enter-active, .ganti-leave-active { transition: none; } }
</style>

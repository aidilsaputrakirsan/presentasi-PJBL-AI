<script setup>
// Enam langkah (sintaks) PjBL di jalur "pertanyaan → karya", dengan peran AI untuk guru dan siswa.
// Per klik (`clicks: 7`): 1–6 = langkah ke-n aktif + panel dua kolom · 7 = pesan penutup.
// Ekspor: semua langkah + daftar ringkas.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const cetak = computed(() => isPrintMode.value)
const k = computed(() => (cetak.value ? 99 : $clicks.value))
const aktif = computed(() => (k.value >= 7 ? 7 : k.value))

const langkah = [
  { no: '01', nama: 'Pertanyaan mendasar', pendek: 'Pertanyaan',
    guru: 'Memunculkan 10 calon pertanyaan pemantik yang dekat dengan kehidupan siswa di Balikpapan.',
    siswa: 'Belum perlu AI. Pertanyaan terbaik lahir dari keresahan siswa sendiri.',
    manusia: 'Guru memilih pertanyaan yang benar-benar relevan dengan kelasnya.' },
  { no: '02', nama: 'Desain rencana', pendek: 'Rencana',
    guru: 'Menurunkan tujuan pembelajaran ke tahapan proyek, lalu menyusun draf rubrik.',
    siswa: 'AI sebagai lawan diskusi: “apa kelemahan ide solusi kami?”',
    manusia: 'Kelompok memutuskan sendiri solusi yang akan dikerjakan.' },
  { no: '03', nama: 'Jadwal', pendek: 'Jadwal',
    guru: 'Menyusun jadwal tiga minggu dengan titik cek kemajuan setiap minggu.',
    siswa: 'Membagi tugas dalam kelompok dan menulis tenggat.',
    manusia: 'Jadwal disesuaikan dengan kalender sekolah yang sebenarnya.' },
  { no: '04', nama: 'Monitoring', pendek: 'Monitoring',
    guru: 'Membaca jejak proses siswa: catatan, versi karya, dan percakapan dengan AI.',
    siswa: 'Membuat prototipe (media, simulasi, desain) dan mencari sumber, lalu mengeceknya.',
    manusia: 'Guru bertatap muka di titik cek, bukan hanya membaca laporan.' },
  { no: '05', nama: 'Menguji hasil', pendek: 'Uji hasil',
    guru: 'Menyusun draf umpan balik dari rubrik untuk tiap kelompok.',
    siswa: 'Meminta AI berperan sebagai juri yang kritis sebelum karya dipamerkan.',
    manusia: 'Nilai tetap diputuskan guru. Draf AI hanya titik awal.' },
  { no: '06', nama: 'Evaluasi', pendek: 'Evaluasi',
    guru: 'Merangkum pola refleksi dari seluruh kelas untuk proyek berikutnya.',
    siswa: 'Menulis refleksi tanpa AI: apa yang saya pelajari, bagian mana yang dibantu AI.',
    manusia: 'Refleksi adalah suara siswa sendiri.' },
]
const W = 1120, Y = 64, R = 22, x0 = 90, x1 = W - 90
const X = langkah.map((_, i) => x0 + ((i + 1) * (x1 - x0)) / 7)
const pj = x1 - x0
const majuPj = computed(() => (aktif.value === 0 ? 0 : aktif.value >= 7 ? pj : X[aktif.value - 1] - x0))
</script>

<template>
  <div :style="{ width: W + 'px' }">
    <svg :width="W" :height="Y + 34" :viewBox="`0 0 ${W} ${Y + 34}`" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <line :x1="x0" :x2="x1" :y1="Y" :y2="Y" stroke="#e1e4ea" stroke-width="2" stroke-dasharray="3 7" />
      <line :x1="x0" :x2="x1" :y1="Y" :y2="Y" stroke="#0b7a6e" stroke-width="3" class="maju" :style="{ strokeDasharray: pj, strokeDashoffset: pj - majuPj }" />
      <circle :cx="x0" :cy="Y" r="6" fill="#7b8190" />
      <text :x="x0" :y="Y - 22" text-anchor="middle" fill="#4a5160" style="font-size:14px;font-family:'Plus Jakarta Sans'">masalah</text>
      <path :d="`M${x1 - 10} ${Y - 9} L${x1} ${Y} L${x1 - 10} ${Y + 9}`" :stroke="k >= 6 ? '#0b7a6e' : '#cbd0d9'" stroke-width="3" />
      <text :x="x1" :y="Y - 22" text-anchor="middle" :fill="k >= 6 ? '#10131a' : '#7b8190'" style="font-size:14px;font-weight:700;font-family:'Plus Jakarta Sans'">karya</text>
      <g v-for="(g, i) in langkah" :key="g.no">
        <circle :cx="X[i]" :cy="Y" :r="aktif === i + 1 ? R + 4 : R" :fill="aktif > i + 1 ? '#0b7a6e' : '#fff'"
                :stroke="aktif > i ? '#0b7a6e' : '#cbd0d9'" :stroke-width="aktif === i + 1 ? 3 : 2" class="titik" />
        <path v-if="aktif > i + 1" :d="`M${X[i] - 8} ${Y + 1} L${X[i] - 2} ${Y + 7} L${X[i] + 9} ${Y - 6}`" stroke="#fff" stroke-width="3.2" />
        <text v-else :x="X[i]" :y="Y + 5" text-anchor="middle" :fill="aktif === i + 1 ? '#0b7a6e' : '#7b8190'" style="font-size:14px;font-weight:800;font-family:'JetBrains Mono'">{{ g.no }}</text>
        <text :x="X[i]" :y="Y - 34" text-anchor="middle" :fill="aktif >= i + 1 ? '#10131a' : '#7b8190'" style="font-size:15px;font-weight:700;font-family:'Plus Jakarta Sans'">{{ g.pendek }}</text>
      </g>
    </svg>

    <div v-if="!cetak" class="fokus">
      <Transition name="ganti" mode="out-in">
        <div v-if="k >= 7" key="akhir" class="akhir">
          <p class="pertanyaan">AI paling membantu guru di <span class="biru">merancang</span>, dan paling membantu siswa di <span class="biru">membuat</span>.</p>
          <p class="contoh">Memilih pertanyaan, memutuskan nilai, dan menulis refleksi tetap dikerjakan manusia.</p>
        </div>
        <div v-else-if="aktif > 0" :key="aktif" class="dua">
          <p class="judul-langkah"><span class="mono-no">{{ langkah[aktif - 1].no }}</span> {{ langkah[aktif - 1].nama }}</p>
          <div>
            <p class="label">AI membantu guru</p>
            <p class="peran">{{ langkah[aktif - 1].guru }}</p>
          </div>
          <div>
            <p class="label">AI membantu siswa</p>
            <p class="peran">{{ langkah[aktif - 1].siswa }}</p>
          </div>
          <p class="manusia"><span class="mono">tetap manusia →</span> {{ langkah[aktif - 1].manusia }}</p>
        </div>
      </Transition>
    </div>
    <div v-else class="ringkas">
      <div v-for="g in langkah" :key="g.no"><span class="no">{{ g.no }}</span><b>{{ g.nama }}</b><span>Guru: {{ g.guru }} Siswa: {{ g.siswa }}</span></div>
    </div>
  </div>
</template>

<style scoped>
p { margin: 0; }
.maju { transition: stroke-dashoffset .7s cubic-bezier(.45,.05,.25,1); }
.titik { transition: r .3s ease, fill .3s ease, stroke .3s ease; }
.fokus { margin-top: 6px; border-top: 1px solid #e1e4ea; padding-top: 24px; min-height: 250px; }
.dua { display: grid; grid-template-columns: 1fr 1fr; column-gap: 56px; row-gap: 22px; }
.label { font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #0b7a6e; margin-bottom: 10px !important; }
.peran { font-weight: 700; font-size: 25px; line-height: 1.28; letter-spacing: -0.015em; color: #10131a; }
.judul-langkah { grid-column: 1 / -1; font-weight: 800; font-size: 20px; color: #10131a; margin-bottom: -6px !important; }
.mono-no { font-family: 'JetBrains Mono', monospace; color: #0b7a6e; font-size: 16px; margin-right: 8px; }
.manusia { grid-column: 1 / -1; font-size: 19px; color: #4a5160; border-top: 1px solid #e1e4ea; padding-top: 16px !important; }
.mono { font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #c0392b; }
.akhir { padding-top: 10px; }
.pertanyaan { font-weight: 800; font-size: 34px; line-height: 1.2; letter-spacing: -0.02em; color: #10131a; max-width: 980px; }
.biru { color: #1f62d6; }
.contoh { font-size: 20px; line-height: 1.45; color: #4a5160; margin-top: 16px !important; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(12px); }
.ganti-leave-to { opacity: 0; transform: translateY(-8px); }
.ringkas { margin-top: 4px; border-top: 1px solid #e1e4ea; }
.ringkas > div { display: grid; grid-template-columns: 40px 190px 1fr; gap: 12px; padding: 7px 0; border-bottom: 1px solid #e1e4ea; font-size: 14px; line-height: 1.35; align-items: baseline; }
.ringkas .no { font-family: 'JetBrains Mono', monospace; color: #0b7a6e; font-size: 13px; }
.ringkas span:last-child { color: #4a5160; }
@media (prefers-reduced-motion: reduce) { .maju, .titik, .ganti-enter-active, .ganti-leave-active { transition: none; } }
</style>

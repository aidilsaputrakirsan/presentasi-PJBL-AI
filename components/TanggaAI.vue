<script setup>
// Tangga pemakaian AI guru: bertanya → memberi konteks → membuat → mendelegasikan.
// Per klik (frontmatter `clicks: 5`): 1–4 = anak tangga ke-n aktif + panel fokus ·
// 5 = penanda "kebanyakan kita di sini" (01) dan "praktik hari ini" (03).
// Ekspor: semua anak tangga + daftar ringkas.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const cetak = computed(() => isPrintMode.value)
const k = computed(() => (cetak.value ? 99 : $clicks.value))
const aktif = computed(() => (k.value >= 5 ? 0 : k.value))

const anak = [
  { no: '01', nama: 'Bertanya', alat: 'ChatGPT · Gemini · Copilot',
    contoh: '“Buatkan 10 soal pilihan ganda tentang hukum Newton.”',
    ket: 'Cepat, tapi hasilnya generik. AI tidak tahu siapa siswa di kelas Bapak/Ibu.' },
  { no: '02', nama: 'Memberi konteks', alat: 'NotebookLM · Gems · Projects',
    contoh: '“Dari buku bab 3 yang saya unggah, buat soal untuk kelas XI. Separuh kelas masih kesulitan membaca grafik.”',
    ket: 'Jawaban berpijak pada dokumen Bapak/Ibu sendiri. Lebih tepat, risiko mengarang turun.' },
  { no: '03', nama: 'Membuat', alat: 'Gemini Canvas · Claude Artifacts · ChatGPT Canvas',
    contoh: '“Buatkan simulasi gerak parabola: siswa menggeser sudut dan kecepatan, lintasannya tergambar.”',
    ket: 'Hasilnya bukan teks, tapi media yang langsung bisa dibuka siswa di HP. Ini yang kita praktikkan siang nanti.' },
  { no: '04', nama: 'Mendelegasikan', alat: 'Claude Code · Antigravity · Codex',
    contoh: '“Buat aplikasi kuis kelas dengan papan skor, coba jalankan sendiri, perbaiki kalau ada error.”',
    ket: 'AI mengerjakan banyak langkah sendiri di komputer. Paling kuat, tapi perlu instalasi dan umumnya berlangganan.' },
]

const W = 1120, dasar = 168, naik = 34, lebar = 258, x0 = 40
const tapak = anak.map((_, i) => ({ x: x0 + i * lebar, y: dasar - (i + 1) * naik }))
const jalur = computed(() => {
  let d = `M${x0} ${dasar}`
  tapak.forEach((t) => { d += ` L${t.x} ${t.y} L${t.x + lebar} ${t.y}` })
  return d
})
</script>

<template>
  <div :style="{ width: W + 'px' }">
    <svg :width="W" :height="dasar + 14" :viewBox="`0 0 ${W} ${dasar + 14}`" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path :d="jalur" stroke="#cbd0d9" stroke-width="2" />
      <g v-for="(a, i) in anak" :key="a.no">
        <line :x1="tapak[i].x" :x2="tapak[i].x + lebar" :y1="tapak[i].y" :y2="tapak[i].y"
              :stroke="aktif === i + 1 ? '#1f62d6' : k > i ? '#0b7a6e' : '#cbd0d9'" :stroke-width="aktif === i + 1 ? 5 : 3" class="tapak" />
        <text :x="tapak[i].x + 4" :y="tapak[i].y - 34" :fill="aktif === i + 1 ? '#1f62d6' : k > i ? '#0b7a6e' : '#7b8190'"
              style="font-size:14px;font-weight:800;font-family:'JetBrains Mono'">{{ a.no }}</text>
        <text :x="tapak[i].x + 4" :y="tapak[i].y - 12" :fill="k > i ? '#10131a' : '#7b8190'"
              style="font-size:21px;font-weight:800;font-family:'Plus Jakarta Sans';letter-spacing:-0.02em">{{ a.nama }}</text>
      </g>
      <g class="muncul" :class="{ ya: k >= 5 }">
        <circle :cx="tapak[0].x + 200" :cy="tapak[0].y" r="9" fill="#c0392b" />
        <text :x="tapak[0].x + 4" :y="tapak[0].y + 30" fill="#c0392b" style="font-size:15px;font-weight:700;font-family:'Plus Jakarta Sans'">kebanyakan kita di sini</text>
        <circle :cx="tapak[2].x + 200" :cy="tapak[2].y" r="9" fill="#1f62d6" />
        <text :x="tapak[2].x + 4" :y="tapak[2].y + 30" fill="#1f62d6" style="font-size:15px;font-weight:700;font-family:'Plus Jakarta Sans'">praktik siang ini</text>
        <text :x="tapak[3].x + 4" :y="tapak[3].y + 30" fill="#4a5160" style="font-size:15px;font-weight:700;font-family:'Plus Jakarta Sans'">saya demokan</text>
      </g>
    </svg>

    <div v-if="!cetak" class="fokus">
      <Transition name="ganti" mode="out-in">
        <div v-if="k >= 5" key="akhir" class="isi">
          <p class="besar biru">↑</p>
          <div>
            <p class="pertanyaan">Naik satu anak tangga saja <span class="biru">sudah mengubah cara mengajar.</span></p>
            <p class="contoh">Tidak perlu langsung ke 04. Mulai dari memberi konteks, lalu membuat satu media untuk satu proyek.</p>
          </div>
        </div>
        <div v-else-if="aktif > 0" :key="aktif" class="isi">
          <p class="besar">{{ anak[aktif - 1].no }}</p>
          <div>
            <p class="nama">{{ anak[aktif - 1].alat }}</p>
            <p class="pertanyaan">{{ anak[aktif - 1].contoh }}</p>
            <p class="contoh">{{ anak[aktif - 1].ket }}</p>
          </div>
        </div>
      </Transition>
    </div>
    <div v-else class="ringkas">
      <div v-for="a in anak" :key="a.no"><span class="no">{{ a.no }}</span><b>{{ a.nama }}</b><span>{{ a.alat }}: {{ a.ket }}</span></div>
    </div>
  </div>
</template>

<style scoped>
p { margin: 0; }
.tapak { transition: stroke .3s ease, stroke-width .3s ease; }
.muncul { opacity: 0; transition: opacity .5s ease; }
.muncul.ya { opacity: 1; }
.fokus { margin-top: 18px; border-top: 1px solid #e1e4ea; padding-top: 22px; min-height: 190px; }
.isi { display: grid; grid-template-columns: 130px 1fr; gap: 24px; align-items: start; }
.besar { font-weight: 800; font-size: 88px; line-height: .9; letter-spacing: -0.04em; color: #0b7a6e; }
.biru { color: #1f62d6 !important; }
.nama { font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #0b7a6e; margin-bottom: 10px !important; }
.pertanyaan { font-weight: 800; font-size: 28px; line-height: 1.22; letter-spacing: -0.02em; color: #10131a; max-width: 900px; }
.contoh { font-size: 19px; line-height: 1.45; color: #4a5160; margin-top: 14px !important; max-width: 880px; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(12px); }
.ganti-leave-to { opacity: 0; transform: translateY(-8px); }
.ringkas { margin-top: 8px; border-top: 1px solid #e1e4ea; }
.ringkas > div { display: grid; grid-template-columns: 44px 190px 1fr; gap: 14px; padding: 9px 0; border-bottom: 1px solid #e1e4ea; font-size: 16px; align-items: baseline; }
.ringkas .no { font-family: 'JetBrains Mono', monospace; color: #0b7a6e; font-size: 14px; }
.ringkas span:last-child { color: #4a5160; }
@media (prefers-reduced-motion: reduce) { .tapak, .muncul, .ganti-enter-active, .ganti-leave-active { transition: none; } }
</style>

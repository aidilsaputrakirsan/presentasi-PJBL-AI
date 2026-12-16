<script setup>
// Sampul: alur hari ini sebagai satu jalur yang naik.
// bertanya ke AI → merancang proyek → membuat media → dipamerkan. Titik kecil bergerak di sepanjang jalur (SMIL).
// Ekspor / reduced-motion: titik diam. Label titik pertama di ATAS titik (kalau di bawah, terpotong tepi SVG).
import { useNav } from '@slidev/client'
const { isPrintMode } = useNav()
const diam = isPrintMode.value || (typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches)

const W = 1120, H = 150
const titik = [
  { x: 40, y: 120, nama: 'bertanya ke AI', jam: 'sesi 2' },
  { x: 380, y: 92, nama: 'merancang proyek', jam: 'sesi 3' },
  { x: 720, y: 58, nama: 'membuat media', jam: 'praktik' },
  { x: 1060, y: 24, nama: 'dipamerkan', jam: 'presentasi' },
]
const d = `M${titik[0].x} ${titik[0].y} C 210 120, 230 92, ${titik[1].x} ${titik[1].y} S 600 58, ${titik[2].x} ${titik[2].y} S 950 24, ${titik[3].x} ${titik[3].y}`
</script>

<template>
  <svg :width="W" :height="H" :viewBox="`0 0 ${W} ${H}`" fill="none" aria-hidden="true">
    <path :d="d" stroke="#cbd0d9" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round" />
    <path :d="d" stroke="#1f62d6" stroke-width="2.5" stroke-linecap="round" :class="{ garis: !diam }" />
    <g v-for="(t, i) in titik" :key="t.nama">
      <circle :cx="t.x" :cy="t.y" :r="i === 3 ? 9 : 7" :fill="i === 3 ? '#1f62d6' : '#fff'" :stroke="i === 3 ? '#1f62d6' : '#0b7a6e'" stroke-width="2.5" />
      <text :x="t.x + (i === 3 ? -16 : 16)" :y="t.y + (i === 0 ? -40 : 30)" :text-anchor="i === 3 ? 'end' : 'start'" fill="#10131a" style="font-size:16px;font-weight:700;font-family:'Instrument Sans'">{{ t.nama }}</text>
      <text :x="t.x + (i === 3 ? -16 : 16)" :y="t.y + (i === 0 ? -21 : 49)" :text-anchor="i === 3 ? 'end' : 'start'" fill="#0b7a6e" style="font-size:13px;font-family:'DM Mono'">{{ t.jam }}</text>
    </g>
    <circle v-if="!diam" r="4" fill="#1f62d6">
      <animateMotion dur="6s" repeatCount="indefinite" :path="d" />
    </circle>
  </svg>
</template>

<style scoped>
.garis { stroke-dasharray: 1400; stroke-dashoffset: 1400; animation: gambar 2.4s cubic-bezier(.45,.05,.25,1) .3s forwards; }
@keyframes gambar { to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .garis { animation: none; stroke-dashoffset: 0; } }
</style>

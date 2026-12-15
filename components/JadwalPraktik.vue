<script setup>
// Garis waktu hands-on 11.30–12.30 (proporsional terhadap menit) + presentasi 13.15.
// Ruas muncul berurutan saat slide dibuka; ekspor: langsung final.
import { ref, watch } from 'vue'
import { useIsSlideActive, useNav } from '@slidev/client'

const aktif = useIsSlideActive()
const { isPrintMode } = useNav()
const jalan = ref(isPrintMode.value)
watch(aktif, (a) => {
  if (isPrintMode.value) return
  jalan.value = false
  if (a) requestAnimationFrame(() => requestAnimationFrame(() => { jalan.value = true }))
}, { immediate: true })

const ruas = [
  { mulai: '11.30', menit: 5, nama: 'Kelompok', isi: '3–4 guru, satu rumpun mapel' },
  { mulai: '11.35', menit: 20, nama: 'Rancang proyek', isi: 'pertanyaan pemantik → rancangan satu halaman', utama: true },
  { mulai: '11.55', menit: 10, nama: 'Kritik & revisi', isi: 'AI berperan sebagai siswa yang kritis' },
  { mulai: '12.05', menit: 20, nama: 'Buat media', isi: 'satu media interaktif untuk proyek itu', utama: true },
  { mulai: '12.25', menit: 5, nama: 'Kumpulkan', isi: 'tautan + rancangan' },
]
</script>

<template>
  <div class="jadwal">
    <div class="pita">
      <div v-for="(r, i) in ruas" :key="r.nama" class="ruas" :class="{ ya: jalan, utama: r.utama }"
           :style="{ flex: Math.max(r.menit, 9), transitionDelay: i * 0.12 + 's' }">
        <span class="jam mono">{{ r.mulai }}</span>
        <span class="batang" />
        <span class="nama">{{ r.nama }}</span>
        <span class="menit mono">{{ r.menit }} menit</span>
        <span class="isi">{{ r.isi }}</span>
      </div>
      <div class="ujung"><span class="jam mono">12.30</span></div>
    </div>
    <div class="lanjut" :class="{ ya: jalan }">
      <span class="mono jam">13.15</span>
      <span><b>Presentasi hasil</b>: 3 menit per kelompok, lalu umpan balik dari kelompok lain.</span>
    </div>
  </div>
</template>

<style scoped>
.mono { font-family: 'JetBrains Mono', monospace; }
.pita { display: flex; gap: 6px; align-items: flex-start; }
.ruas { display: flex; flex-direction: column; gap: 6px; min-width: 0; opacity: 0; transform: translateY(10px); transition: opacity .45s ease, transform .45s cubic-bezier(.2,.7,.2,1); }
.ruas.ya { opacity: 1; transform: none; }
.jam { font-size: 14px; color: #4a5160; }
.batang { height: 10px; border-radius: 5px; background: #cbd0d9; }
.ruas.utama .batang { background: #1f62d6; height: 16px; margin-top: -3px; margin-bottom: -3px; }
.nama { font-weight: 800; font-size: 19px; line-height: 1.15; letter-spacing: -0.015em; color: #10131a; margin-top: 8px; }
.menit { font-size: 13px; color: #0b7a6e; }
.isi { font-size: 15px; line-height: 1.35; color: #4a5160; padding-right: 8px; }
.ujung { flex: none; }
.lanjut { display: flex; gap: 18px; align-items: baseline; margin-top: 30px; padding-top: 18px; border-top: 1px solid #e1e4ea; font-size: 20px; opacity: 0; transition: opacity .5s ease .7s; }
.lanjut.ya { opacity: 1; }
.lanjut .jam { font-size: 16px; color: #1f62d6; font-weight: 700; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>

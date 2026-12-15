<script setup>
// AI Assessment Scale (Perkins, Furze, Roe & MacVaugh, 2024): lima tingkat izin pemakaian AI dalam tugas.
// Per klik (`clicks: 6`): 1–5 = tingkat ke-n aktif + penjelasan · 6 = satu proyek PjBL dipetakan ke tingkat berbeda per tahap.
// Ekspor: semua tingkat + pemetaan.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const cetak = computed(() => isPrintMode.value)
const k = computed(() => (cetak.value ? 99 : $clicks.value))
const aktif = computed(() => (k.value >= 6 ? 0 : k.value))

const tingkat = [
  { nama: 'Tanpa AI', isi: 'Dikerjakan sendiri, biasanya di kelas dan diawasi.', tahap: 'refleksi, presentasi lisan' },
  { nama: 'AI untuk merencanakan', isi: 'AI boleh dipakai untuk curah gagasan dan menyusun kerangka. Karya akhir dibuat siswa.', tahap: 'mencari ide solusi' },
  { nama: 'Berkolaborasi', isi: 'AI membantu menyusun dan memperbaiki. Siswa menilai, mengubah, dan menandai bagian dari AI.', tahap: 'riset, draf laporan' },
  { nama: 'AI penuh', isi: 'AI boleh dipakai di semua bagian. Yang dinilai: arahan siswa dan penilaian kritisnya.', tahap: 'membuat media/prototipe' },
  { nama: 'Eksplorasi AI', isi: 'AI dipakai secara kreatif untuk membuat hal baru, misalnya alat atau aplikasi buatan sendiri.', tahap: 'proyek informatika' },
]
const warna = ['#10131a', '#0b7a6e', '#1f62d6', '#6b4fd6', '#a86b00']
</script>

<template>
  <div class="skala">
    <div class="pita">
      <div v-for="(t, i) in tingkat" :key="t.nama" class="ruas" :class="{ aktif: aktif === i + 1, redup: aktif && aktif !== i + 1 }">
        <span class="garis" :style="{ background: warna[i] }" />
        <span class="no mono" :style="{ color: warna[i] }">{{ i + 1 }}</span>
        <span class="nama">{{ t.nama }}</span>
        <span class="tahap" :class="{ ya: k >= 6 }"><span class="mono">tahap →</span> {{ t.tahap }}</span>
      </div>
    </div>

    <div v-if="!cetak" class="fokus">
      <Transition name="ganti" mode="out-in">
        <div v-if="k >= 6" key="akhir">
          <p class="besar">Satu proyek, <span class="biru">tingkat yang berbeda di setiap tahap.</span></p>
          <p class="kecil">Tulis tingkatnya di lembar tugas, supaya siswa tidak perlu menebak “boleh pakai AI atau tidak?”</p>
        </div>
        <div v-else-if="aktif > 0" :key="aktif">
          <p class="besar">{{ tingkat[aktif - 1].isi }}</p>
        </div>
        <div v-else key="awal">
          <p class="kecil">Pertanyaannya bukan “boleh pakai AI atau tidak?”, tetapi <b>“sampai tingkat berapa, untuk tahap yang mana?”</b></p>
        </div>
      </Transition>
    </div>
  </div>
</template>

<style scoped>
p { margin: 0; }
.mono { font-family: 'JetBrains Mono', monospace; }
.pita { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; }
.ruas { display: flex; flex-direction: column; gap: 6px; transition: opacity .3s ease; }
.ruas.redup { opacity: .35; }
.garis { height: 6px; border-radius: 3px; transition: height .3s ease; }
.ruas.aktif .garis { height: 12px; }
.no { font-weight: 800; font-size: 34px; line-height: 1; margin-top: 10px; }
.nama { font-weight: 800; font-size: 21px; line-height: 1.15; letter-spacing: -0.015em; color: #10131a; }
.tahap { font-size: 16px; color: #4a5160; line-height: 1.35; margin-top: 8px; padding-top: 8px; border-top: 1px dashed #cbd0d9; opacity: 0; transform: translateY(6px); transition: opacity .4s ease, transform .4s ease; }
.tahap.ya { opacity: 1; transform: none; }
.tahap .mono { font-size: 13px; color: #1f62d6; }
.fokus { margin-top: 26px; border-top: 1px solid #e1e4ea; padding-top: 22px; min-height: 120px; }
.besar { font-weight: 800; font-size: 30px; line-height: 1.22; letter-spacing: -0.02em; color: #10131a; max-width: 1000px; }
.biru { color: #1f62d6; }
.kecil { font-size: 21px; color: #4a5160; margin-top: 10px !important; line-height: 1.45; }
.kecil b { color: #10131a; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(12px); }
.ganti-leave-to { opacity: 0; transform: translateY(-8px); }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>

<script setup>
// Header berjalan yang sama di semua slide (kecuali sampul):
// kiri = judul materi · tengah = penanda posisi di empat sesi hari ini · kanan = nama bagian + ikon 3D sesi.
// Sesi dibaca dari awalan frontmatter `bagian` (Sesi 1 / Sesi 3 / Praktik / Presentasi|Penutup).
// Kanan bawah: nomor halaman. HARUS global-top.
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentSlideRoute, currentPage, total } = useNav()
const fm = computed(() => currentSlideRoute.value?.meta?.slide?.frontmatter || {})
const bagian = computed(() => String(fm.value.bagian || ''))

const sesi = [
  { nama: 'sesi 1 · AI', awalan: ['Sesi 1'], ikon: 'computer' },
  { nama: 'sesi 3 · PjBL', awalan: ['Sesi 3'], ikon: 'puzzle' },
  { nama: 'praktik', awalan: ['Praktik'], ikon: 'tool' },
  { nama: 'presentasi', awalan: ['Presentasi', 'Penutup'], ikon: 'megaphone' },
]
const kini = computed(() => sesi.findIndex((s) => s.awalan.some((a) => bagian.value.startsWith(a))))
const ikon = computed(() => {
  if (kini.value >= 0) return sesi[kini.value].ikon
  return bagian.value.startsWith('Referensi') ? 'file-text' : 'notebook'
})
const src = (n) => import.meta.env.BASE_URL + '3d/' + n + '.png'
const tampil = (b) => b.replace(/^(Sesi [13]|Praktik|Presentasi) · /, '')
</script>

<template>
  <template v-if="fm.layout !== 'cover'">
    <header class="kepala">
      <span class="merek">AI <span class="dan">&amp;</span> <span class="biru">PjBL</span> di kelas</span>
      <nav class="jalur" aria-label="posisi sesi">
        <span v-for="(s, i) in sesi" :key="s.nama" class="ruas" :class="{ kini: i === kini, lewat: kini > i }">
          <i />{{ s.nama }}
        </span>
      </nav>
      <span class="bagian">
        <span v-if="bagian">{{ tampil(bagian) }}</span>
        <Transition name="ikon" mode="out-in">
          <img :key="ikon" :src="src(ikon)" alt="" class="ikon">
        </Transition>
      </span>
    </header>
    <footer class="kaki">
      <span style="color: #4a5160">{{ String(currentPage).padStart(2, '0') }}</span> / {{ total }}
    </footer>
  </template>
</template>

<style scoped>
.kepala { position: absolute; left: 80px; right: 80px; top: 0; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center;
  padding: 20px 0 10px; border-bottom: 1px solid #e1e4ea; font-family: 'Plus Jakarta Sans', sans-serif; }
.merek { font-weight: 800; font-size: 16px; letter-spacing: -0.01em; color: #10131a; }
.dan { color: #7b8190; font-weight: 500; }
.biru { color: #1f62d6; }
.jalur { display: flex; gap: 18px; font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #9aa0ad; }
.ruas { display: flex; flex-direction: column; gap: 5px; transition: color .3s ease; }
.ruas i { display: block; height: 3px; width: 100%; min-width: 64px; border-radius: 2px; background: #e1e4ea; transition: background .3s ease; }
.ruas.lewat { color: #4a5160; }
.ruas.lewat i { background: #0b7a6e; }
.ruas.kini { color: #1f62d6; font-weight: 600; }
.ruas.kini i { background: #1f62d6; }
.bagian { justify-self: end; display: flex; align-items: center; gap: 10px; font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #7b8190; }
.ikon { width: 32px; height: 32px; display: block; }
.ikon-enter-active, .ikon-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ikon-enter-from { opacity: 0; transform: translateY(6px) scale(.8); }
.ikon-leave-to { opacity: 0; transform: translateY(-6px) scale(.8); }
.kaki { position: absolute; right: 0; bottom: 0; padding: 0 80px 24px; font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #7b8190; }
</style>

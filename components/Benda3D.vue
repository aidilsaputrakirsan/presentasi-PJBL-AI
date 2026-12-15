<script setup>
// Objek 3D dari public/3d/<nama>.png (3dicons.co, gaya "premium", lisensi CC0).
// Saat slide dibuka: objek muncul (naik + berputar sedikit), lalu terus bergerak pelan sesuai `gerak`:
//   melayang = naik-turun · berayun = bergoyang seperti bandul · putar = miring kiri-kanan perlahan.
// Bayangan lembut di bawahnya ikut mengecil saat objek naik. Ekspor & reduced-motion: diam.
import { computed, ref, watch } from 'vue'
import { useIsSlideActive, useNav } from '@slidev/client'

const props = defineProps({
  nama: { type: String, required: true },
  ukuran: { type: Number, default: 120 },
  gerak: { type: String, default: 'melayang' },
  tunda: { type: Number, default: 0 },   // detik sebelum muncul, supaya beberapa objek bergantian
  miring: { type: Number, default: 0 },  // derajat
  bayang: { type: Boolean, default: true },
})
const { isPrintMode } = useNav()
const aktif = useIsSlideActive()
const src = import.meta.env.BASE_URL + '3d/' + props.nama + '.png'

// kunci berubah tiap slide dibuka → animasi masuk diputar ulang
const putaran = ref(0)
watch(aktif, (a) => { if (a) putaran.value++ }, { immediate: true })
const gaya = computed(() => ({ width: props.ukuran + 'px', '--tunda': props.tunda + 's', '--miring': props.miring + 'deg' }))
</script>

<template>
  <div :key="putaran" class="benda" :class="[gerak, { diam: isPrintMode }]" :style="gaya" aria-hidden="true">
    <div class="masuk">
      <img :src="src" alt="" :style="{ width: ukuran + 'px', height: ukuran + 'px' }">
    </div>
    <span v-if="bayang" class="bayang" />
  </div>
</template>

<style scoped>
.benda { display: inline-flex; flex-direction: column; align-items: center; flex: none; }
.masuk { animation: masuk .9s cubic-bezier(.2,.9,.25,1.15) both; animation-delay: var(--tunda); }
.benda img { display: block; transform: rotate(var(--miring)); animation: 5s ease-in-out calc(var(--tunda) + .9s) infinite both; }
.melayang img { animation-name: melayang; }
.berayun img { animation-name: berayun; transform-origin: 50% 10%; animation-duration: 3.6s; }
.putar img { animation-name: putar; animation-duration: 7s; }
.bayang { width: 55%; height: 10px; margin-top: 2px; border-radius: 50%; background: rgba(16, 19, 26, .16); filter: blur(5px);
  animation: masuk-bayang .9s ease both, bayang 5s ease-in-out calc(var(--tunda) + .9s) infinite; animation-delay: var(--tunda), calc(var(--tunda) + .9s); }
.berayun .bayang { animation-duration: .9s, 3.6s; }
.putar .bayang { animation-duration: .9s, 7s; }

@keyframes masuk { from { opacity: 0; transform: translateY(26px) scale(.7) rotate(-14deg); } to { opacity: 1; transform: none; } }
@keyframes masuk-bayang { from { opacity: 0; transform: scaleX(.3); } to { opacity: 1; transform: none; } }
@keyframes melayang { 0%, 100% { transform: translateY(0) rotate(var(--miring)); } 50% { transform: translateY(-12px) rotate(calc(var(--miring) + 3deg)); } }
@keyframes berayun { 0%, 100% { transform: rotate(calc(var(--miring) - 7deg)); } 50% { transform: rotate(calc(var(--miring) + 7deg)); } }
@keyframes putar { 0%, 100% { transform: rotate(var(--miring)) scale(1); } 25% { transform: rotate(calc(var(--miring) - 6deg)) scale(1.03); } 75% { transform: rotate(calc(var(--miring) + 6deg)) scale(.98); } }
@keyframes bayang { 0%, 100% { transform: scaleX(1); opacity: 1; } 50% { transform: scaleX(.8); opacity: .55; } }

.diam .masuk, .diam img, .diam .bayang { animation: none !important; opacity: 1; }
@media (prefers-reduced-motion: reduce) { .masuk, .benda img, .bayang { animation: none !important; } }
</style>

<script setup>
// Maskot "asisten AI": robot 3D animasi Lottie (LottieFiles, Lottie Simple License).
// File di public/lottie/robot-<pose>.json. Berputar hanya saat slide aktif; mode ekspor = satu frame diam.
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useIsSlideActive, useNav } from '@slidev/client'
import lottie from 'lottie-web/build/player/lottie_svg'

const props = defineProps({
  pose: { type: String, default: 'halo' }, // halo | pikir | kerja | macet
  ukuran: { type: Number, default: 220 },
  cermin: Boolean, // balik kiri-kanan
})
const el = ref(null)
const aktif = useIsSlideActive()
const { isPrintMode } = useNav()
let anim = null

function sinkron() {
  if (!anim) return
  if (isPrintMode.value) anim.goToAndStop(Math.floor(anim.totalFrames * 0.25), true)
  else if (aktif.value) anim.play()
  else anim.pause()
}

onMounted(async () => {
  const data = await fetch(import.meta.env.BASE_URL + 'lottie/robot-' + props.pose + '.json').then(r => r.json())
  anim = lottie.loadAnimation({
    container: el.value, renderer: 'svg', loop: true, autoplay: false, animationData: data,
    rendererSettings: { preserveAspectRatio: 'xMidYMid meet' },
  })
  anim.addEventListener('DOMLoaded', sinkron)
})
watch([aktif, isPrintMode], sinkron)
onBeforeUnmount(() => anim?.destroy())
</script>

<template>
  <div ref="el" class="robot-ai" aria-hidden="true"
       :style="{ width: ukuran + 'px', height: ukuran + 'px', transform: cermin ? 'scaleX(-1)' : undefined }" />
</template>

<style scoped>
.robot-ai { flex: none; pointer-events: none; }
</style>

<script setup>
// Hitung mundur di slide. Klik angka = mulai / jeda; klik "ulang" = kembali ke awal.
// Sisa waktu tetap berjalan walau pindah slide (dihitung dari jam, bukan interval).
// Warna: biru → merah saat sisa ≤ 10%. Mode ekspor: tampil diam di waktu penuh.
import { computed, onBeforeUnmount, ref } from 'vue'
import { useNav } from '@slidev/client'

const props = defineProps({
  menit: { type: Number, default: 3 },
  label: { type: String, default: 'sisa waktu' },
  besar: { type: Boolean, default: false },
})
const { isPrintMode } = useNav()
const total = props.menit * 60 * 1000
const sisa = ref(total)
const jalan = ref(false)
let selesaiPada = 0, timer = null

function detak() { sisa.value = Math.max(0, selesaiPada - Date.now()); if (!sisa.value) berhenti() }
function mulai() { if (!sisa.value) sisa.value = total; selesaiPada = Date.now() + sisa.value; jalan.value = true; timer = setInterval(detak, 250) }
function berhenti() { jalan.value = false; clearInterval(timer) }
// blur: fokus dilepas agar tombol panah/clicker tetap memindah slide
const tombol = (e) => { e?.currentTarget?.blur(); jalan.value ? berhenti() : mulai() }
function ulang(e) { e?.currentTarget?.blur(); berhenti(); sisa.value = total }
onBeforeUnmount(() => clearInterval(timer))

const teks = computed(() => {
  const d = Math.ceil(sisa.value / 1000)
  return String(Math.floor(d / 60)).padStart(2, '0') + ':' + String(d % 60).padStart(2, '0')
})
const persen = computed(() => (sisa.value / total) * 100)
const kritis = computed(() => sisa.value <= total * 0.1)
</script>

<template>
  <div class="hm" :class="{ besar, kritis, habis: !sisa }">
    <p class="label-kolom">{{ !sisa ? 'waktu habis' : label }}</p>
    <button class="angka" :title="jalan ? 'jeda' : 'mulai'" @click.stop="tombol($event)">{{ teks }}</button>
    <div class="batang"><span :style="{ width: persen + '%' }" /></div>
    <div v-if="!isPrintMode" class="aksi">
      <button @click.stop="tombol($event)">{{ jalan ? 'jeda' : (sisa < total && sisa ? 'lanjut' : 'mulai') }}</button>
      <button @click.stop="ulang($event)">ulang</button>
    </div>
  </div>
</template>

<style scoped>
.hm { width: 100%; }
.angka { all: unset; cursor: pointer; display: block; font: 700 54px/1 'JetBrains Mono', monospace; letter-spacing: -.02em; color: #1f62d6; margin: 4px 0 10px; font-variant-numeric: tabular-nums; }
.besar .angka { font-size: 96px; }
.batang { height: 8px; border-radius: 99px; background: #e1e4ea; overflow: hidden; }
.batang span { display: block; height: 100%; background: #1f62d6; border-radius: 99px; transition: width .25s linear, background .3s; }
.kritis .angka { color: #c0392b; } .kritis .batang span { background: #c0392b; }
.habis .angka { animation: kedip 1s steps(2) infinite; }
@keyframes kedip { 50% { opacity: .25; } }
.aksi { display: flex; gap: 8px; margin-top: 10px; }
.aksi button { all: unset; cursor: pointer; font: 13px 'JetBrains Mono', monospace; color: #4a5160; border: 1px solid #cbd0d9; border-radius: 99px; padding: 3px 12px; background: #fff; }
.aksi button:hover { color: #10131a; border-color: #10131a; }
</style>

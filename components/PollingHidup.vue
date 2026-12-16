<script setup>
// Polling hidup: peserta memindai QR → public/polling/ → suara dikirim ke ntfy.sh/<TOPIK>.
// Slide membaca riwayat (12 jam terakhir) lalu berlangganan SSE; satu suara per HP (suara terakhir dipakai).
// Tombol "kosongkan" menyimpan waktu mulai di localStorage; suara sebelum itu diabaikan (mis. sisa gladi).
// Mode ekspor: batang kosong + QR.
import { computed, onBeforeUnmount, onMounted, reactive, ref } from 'vue'
import { useNav } from '@slidev/client'
import { PILIHAN, TOPIK, URL_PESERTA } from './polling.config.js'

const { isPrintMode } = useNav()
const suara = reactive(new Map()) // id HP → [indeks pilihan]
const tersambung = ref(false)
const kunciMulai = 'polling-mulai-' + TOPIK
let mulai = +(localStorage.getItem(kunciMulai) || 0)
let es = null

function terima(m) {
  if (m.event !== 'message' || m.time < mulai) return
  try { const d = JSON.parse(m.message); if (d.id && Array.isArray(d.p)) suara.set(d.id, d.p.filter(i => i >= 0 && i < PILIHAN.length)) } catch {}
}
async function sambung() {
  try {
    const teks = await (await fetch(`https://ntfy.sh/${TOPIK}/json?poll=1&since=12h`)).text()
    teks.split('\n').filter(Boolean).forEach(b => terima(JSON.parse(b)))
  } catch {}
  es = new EventSource(`https://ntfy.sh/${TOPIK}/sse`)
  es.onopen = () => { tersambung.value = true }
  es.onerror = () => { tersambung.value = false }
  es.onmessage = e => terima(JSON.parse(e.data))
}
function kosongkan(e) {
  e.currentTarget.blur()
  mulai = Math.floor(Date.now() / 1000); localStorage.setItem(kunciMulai, String(mulai)); suara.clear()
}
onMounted(() => { if (!isPrintMode.value) sambung() })
onBeforeUnmount(() => es?.close())

const jumlah = computed(() => PILIHAN.map((_, i) => [...suara.values()].filter(p => p.includes(i)).length))
const responden = computed(() => suara.size)
const terbanyak = computed(() => Math.max(...jumlah.value))
const urlPendek = URL_PESERTA.replace('https://', '').replace(/\/$/, '')
const qr = import.meta.env.BASE_URL + 'qr-polling.svg'
</script>

<template>
  <div class="ph">
    <div class="hasil">
      <div v-for="(p, i) in PILIHAN" :key="p" class="baris-p" :class="{ puncak: jumlah[i] && jumlah[i] === terbanyak }">
        <span class="nama-p">{{ p }}</span>
        <div class="trek"><span :style="{ width: (responden ? jumlah[i] / responden * 100 : 0) + '%' }" /></div>
        <b class="n">{{ jumlah[i] }}</b>
      </div>
    </div>
    <div class="samping">
      <img :src="qr" alt="QR polling">
      <p class="label-kolom">pindai &amp; pilih</p>
      <p class="mono url">{{ urlPendek }}</p>
      <p class="total"><b>{{ responden }}</b> guru menjawab</p>
      <p v-if="!isPrintMode" class="status">
        <i :class="{ on: tersambung }" />{{ tersambung ? 'langsung' : 'menyambung…' }}
        <button @click.stop="kosongkan($event)">kosongkan</button>
      </p>
    </div>
  </div>
</template>

<style scoped>
.ph { display: grid; grid-template-columns: 1fr 230px; gap: 48px; align-items: start; }
.baris-p { display: grid; grid-template-columns: 300px 1fr 44px; gap: 16px; align-items: center; padding: 9px 0; border-top: 1px solid #e1e4ea; }
.baris-p:first-child { border-top: 0; }
.nama-p { font-size: 20px; }
.trek { height: 22px; background: #eceff3; border-radius: 6px; overflow: hidden; }
.trek span { display: block; height: 100%; background: #9db7e6; border-radius: 6px; transition: width .6s cubic-bezier(.2,.7,.2,1); }
.puncak .trek span { background: #1f62d6; } .puncak .nama-p { font-weight: 700; }
.n { font: 700 20px 'JetBrains Mono', monospace; text-align: right; }
.samping img { width: 190px; height: 190px; display: block; border-radius: 10px; }
.samping p { margin: 6px 0 0; }
.url { font-size: 12.5px; color: #4a5160; word-break: break-all; }
.total { font-size: 18px; margin-top: 14px !important; } .total b { font: 700 30px 'JetBrains Mono', monospace; color: #1f62d6; }
.status { font: 12px 'JetBrains Mono', monospace; color: #7b8190; display: flex; align-items: center; gap: 6px; }
.status i { width: 8px; height: 8px; border-radius: 50%; background: #c9ced8; } .status i.on { background: #0b7a6e; }
.status button { all: unset; cursor: pointer; margin-left: auto; text-decoration: underline; }
</style>

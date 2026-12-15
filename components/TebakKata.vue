<script setup>
// "Otak" AI = model bahasa yang menebak kata berikutnya (adaptasi terang dari SIMFONI).
// Contoh sekolah: angka penelitian yang terdengar meyakinkan. Peluang = ILUSTRASI, bukan data.
// Per klik (`clicks: 3`): 1 = kandidat + peluang · 2 = model memilih, jawaban terdengar yakin · 3 = kesimpulan.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const kandidat = [
  { kata: '23%', p: 31 },
  { kata: '18%', p: 24 },
  { kata: '35%', p: 18 },
  { kata: '“belum ada datanya”', p: 3, jujur: true },
]
</script>

<template>
  <div class="tebak">
    <div class="kiri">
      <p class="label">pertanyaan siswa ke AI</p>
      <p class="gelembung">“Berapa persen PjBL menaikkan nilai siswa SMA di Kalimantan Timur?”</p>

      <p class="label" style="margin-top:22px">jawaban model, kata demi kata</p>
      <p class="jawaban">
        Menurut penelitian, PjBL menaikkan nilai siswa SMA di Kaltim sebesar
        <span class="slot" :class="{ isi: k >= 2 }">{{ k >= 2 ? '23%' : '…' }}</span><span v-if="k >= 2">.</span>
      </p>
      <p class="yakin" :class="{ ya: k >= 2 }">Terdengar yakin, tanpa judul penelitian atau sumber.</p>
    </div>

    <div class="kanan" :class="{ ya: k >= 1 }">
      <p class="label">kata berikutnya yang paling mungkin <span class="ilustrasi">(ilustrasi)</span></p>
      <div v-for="(c, i) in kandidat" :key="c.kata" class="baris" :class="{ pilih: k >= 2 && i === 0, jujur: c.jujur }">
        <span class="kata">{{ c.kata }}</span>
        <span class="batang"><span :style="{ width: (k >= 1 ? c.p * 2.6 : 0) + '%', transitionDelay: i * 0.12 + 's' }" /></span>
        <span class="p mono">{{ c.p }}%</span>
      </div>
    </div>

    <div class="simpul" :class="{ ya: k >= 3 }">
      <p class="besar">Model tidak membaca penelitian itu. <span class="biru">Ia menebak angka yang paling mungkin.</span> Itulah halusinasi.</p>
      <p class="kecil">Kalau jawaban ini masuk ke laporan siswa, pertanyaan guru cukup satu: <b>sumbernya mana?</b></p>
    </div>
  </div>
</template>

<style scoped>
.tebak { display: grid; grid-template-columns: 1fr 1fr; column-gap: 56px; row-gap: 28px; }
p { margin: 0; }
.label { font-family: 'JetBrains Mono', monospace; font-size: 14px; color: #0b7a6e; margin-bottom: 10px !important; }
.ilustrasi { color: #7b8190; }
.gelembung { font-weight: 600; font-size: 21px; line-height: 1.35; border: 1px solid #cbd0d9; border-radius: 18px 18px 18px 4px; padding: 14px 18px; background: #fff; }
.jawaban { font-weight: 700; font-size: 24px; line-height: 1.4; color: #10131a; }
.slot { display: inline-block; min-width: 80px; border-bottom: 2px dashed #7b8190; color: #7b8190; transition: all .4s ease; text-align: center; }
.slot.isi { border-bottom-color: #1f62d6; color: #1f62d6; }
.yakin { font-size: 16px; color: #4a5160; margin-top: 10px !important; opacity: 0; transition: opacity .4s ease .3s; }
.yakin.ya { opacity: 1; }
.kanan { opacity: 0; transform: translateY(10px); transition: opacity .45s ease, transform .45s cubic-bezier(.2,.7,.2,1); }
.kanan.ya { opacity: 1; transform: none; }
.baris { display: grid; grid-template-columns: 200px 1fr 52px; gap: 14px; align-items: center; padding: 10px 0; border-bottom: 1px solid #e1e4ea; }
.kata { font-size: 18px; font-weight: 700; color: #10131a; }
.batang { height: 12px; border-radius: 6px; background: #eceff3; overflow: hidden; }
.batang > span { display: block; height: 100%; border-radius: 6px; background: #b4bac5; transition: width .8s cubic-bezier(.2,.7,.2,1), background .3s ease; }
.p { text-align: right; font-size: 16px; color: #4a5160; }
.baris.pilih .kata, .baris.pilih .p { color: #1f62d6; }
.baris.pilih .batang > span { background: #1f62d6; }
.baris.jujur .kata { color: #7b8190; font-style: italic; font-weight: 500; }
.simpul { grid-column: 1 / -1; border-top: 1px solid #e1e4ea; padding-top: 22px; opacity: 0; transform: translateY(10px); transition: opacity .45s ease, transform .45s cubic-bezier(.2,.7,.2,1); }
.simpul.ya { opacity: 1; transform: none; }
.besar { font-weight: 800; font-size: 28px; line-height: 1.25; letter-spacing: -0.02em; color: #10131a; }
.biru { color: #1f62d6; }
.kecil { font-size: 18px; color: #4a5160; margin-top: 10px !important; }
.kecil b { color: #0b7a6e; }
.mono { font-family: 'JetBrains Mono', monospace; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>

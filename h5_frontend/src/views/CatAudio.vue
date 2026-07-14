<template>
  <div class="page">
    <h2>猫语音频 🔊</h2>
    <p class="sub">点击播放，观察猫咪的反应</p>
    <div class="tabs">
      <button v-for="t in tabs" :key="t.key" :class="{ active: tab === t.key }" @click="tab = t.key">{{ t.label }}</button>
    </div>
    <div v-for="a in filtered" :key="a.id" class="item" :style="{ background: bg[a.category] || '#f5f5f5' }">
      <span class="icon">{{ a.icon }}</span>
      <div class="info">
        <h3>{{ a.name }}</h3>
        <p>{{ a.description }}</p>
        <span class="meta">{{ lb[a.category] }} · {{ a.duration }}秒</span>
      </div>
      <button class="play" @click="play(a)">▶</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'

let currentAudio = null

const audios = ref([])
const tab = ref('all')
const tabs = [
  { key: 'all', label: '全部' }, { key: 'need', label: '需求类' },
  { key: 'emotion', label: '情绪类' }, { key: 'behavior', label: '行为类' }, { key: 'social', label: '社交类' },
]
const bg = { need: '#FFF3E0', emotion: '#FCE4EC', behavior: '#E3F2FD', social: '#E8F5E9' }
const lb = { need: '需求类', emotion: '情绪类', behavior: '行为类', social: '社交类' }

const filtered = computed(() => tab.value === 'all' ? audios.value : audios.value.filter(a => a.category === tab.value))

onMounted(async () => { try { audios.value = (await api.get('/cat-audios/')).data } catch (e) { } })

const play = (item) => {
  if (!item.audio_file) return alert('暂无音频文件')
  if (currentAudio) {
    currentAudio.pause()
    currentAudio.currentTime = 0
  }
  currentAudio = new Audio(item.audio_file)
  currentAudio.play().catch(() => alert('播放失败'))
}
</script>

<style scoped>
.page { padding: 16px; }
h2 { font-size: 22px; }
.sub { color: #999; font-size: 13px; margin-bottom: 14px; }
.tabs { display: flex; gap: 8px; margin-bottom: 16px; overflow-x: auto; }
.tabs button { padding: 6px 16px; border-radius: 18px; border: 1px solid #e0e0e0; background: #fff; font-size: 13px; white-space: nowrap; cursor: pointer; }
.tabs button.active { background: #FF9800; color: #fff; border-color: #FF9800; }
.item { display: flex; align-items: center; padding: 14px; border-radius: 14px; gap: 12px; margin-bottom: 10px; }
.icon { font-size: 26px; }
.info { flex: 1; }
.info h3 { font-size: 15px; margin-bottom: 2px; }
.info p { font-size: 11px; color: #666; margin-bottom: 4px; }
.meta { font-size: 11px; color: #999; }
.play { width: 40px; height: 40px; border-radius: 50%; background: #fff; border: none; font-size: 16px; box-shadow: 0 2px 6px rgba(0,0,0,0.08); cursor: pointer; flex-shrink: 0; }
</style>

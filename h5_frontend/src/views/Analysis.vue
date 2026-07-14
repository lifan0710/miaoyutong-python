<template>
  <div class="page">
    <h2>猫语分析仪 🎙️</h2>
    <p class="sub">录下猫咪叫声，AI 实时解读情绪</p>
    <div class="card">
      <div class="wave"><span>{{ recording ? '正在录音...' : loading ? '分析中...' : '声波图将在录音时显示' }}</span></div>
      <button class="btn" :class="{ on: recording }" @click="analyze" :disabled="loading">
        {{ recording ? '⏹ 停止' : '🎤 按下录音' }}
      </button>
      <p class="tip">最长录制8秒 · 建议安静环境</p>
    </div>
    <div v-if="result" class="result">
      <span class="emoji">{{ result.emoji }}</span>
      <span class="tag">{{ result.emotion_display }}</span>
      <p>置信度：{{ (result.confidence * 100).toFixed(0) }}%</p>
      <p>{{ result.description }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '../api'

const recording = ref(false)
const loading = ref(false)
const result = ref(null)

const analyze = async () => {
  if (loading.value) return
  recording.value = true; loading.value = true
  setTimeout(async () => {
    try { result.value = (await api.post('/analysis-records/analyze/', { waveform: Array.from({ length: 50 }, () => Math.random() * 100) })).data }
    catch (e) { alert('分析失败') }
    recording.value = false; loading.value = false
  }, 2000)
}
</script>

<style scoped>
.page { padding: 16px; }
h2 { font-size: 22px; }
.sub { color: #999; font-size: 13px; margin: 4px 0 16px; }
.card { background: #fff; border-radius: 16px; padding: 24px 20px; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,0.05); margin-bottom: 16px; }
.wave { height: 64px; background: #f5f5f5; border-radius: 10px; margin-bottom: 20px; display: flex; align-items: center; justify-content: center; }
.wave span { color: #ccc; font-size: 13px; }
.btn { width: 88px; height: 88px; border-radius: 50%; border: none; background: linear-gradient(135deg, #FFD54F, #FF9800); color: #fff; font-size: 13px; cursor: pointer; box-shadow: 0 4px 16px rgba(255,152,0,0.35); }
.btn.on { background: linear-gradient(135deg, #ef5350, #d32f2f); box-shadow: 0 4px 16px rgba(244,67,54,0.35); }
.tip { color: #999; font-size: 11px; margin-top: 12px; }
.result { background: #fff; border-radius: 14px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }
.emoji { font-size: 36px; margin-right: 8px; vertical-align: middle; }
.tag { display: inline-block; background: #FFF3E0; color: #FF9800; padding: 3px 14px; border-radius: 14px; font-size: 13px; vertical-align: middle; }
.result p { color: #666; font-size: 13px; margin-top: 8px; line-height: 1.5; }
</style>

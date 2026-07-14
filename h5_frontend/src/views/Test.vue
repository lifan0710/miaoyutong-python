<template>
  <div class="page">
    <h2>性格测试 🧠</h2>
    <p class="sub">8道题发现猫咪真实性格</p>

    <div v-if="step === 'input'" class="card">
      <span class="cat">🐱</span>
      <h3>猫咪性格测试</h3>
      <p>通过8道日常行为问题，深度分析你家猫咪的性格类型。</p>
      <input v-model="catName" placeholder="输入猫咪的名字" />
      <button class="btn" @click="step = 'quiz'" :disabled="!catName">开始测试</button>
    </div>

    <div v-if="step === 'quiz'" class="card">
      <div class="bar"><div :style="{ width: ((idx + 1) / questions.length * 100) + '%' }"></div></div>
      <span class="num">问题 {{ idx + 1 }}/{{ questions.length }}</span>
      <h3 class="q">{{ cur?.question_text }}</h3>
      <button v-for="o in cur?.options" :key="o.id" :class="['opt', { sel: answers[cur.id] === o.id }]" @click="answers[cur.id] = o.id">{{ o.option_text }}</button>
      <div class="nav">
        <button v-if="idx > 0" @click="idx--">上一题</button>
        <button v-if="idx < questions.length - 1" @click="idx++" :disabled="!answers[cur.id]" class="ok">下一题</button>
        <button v-else @click="submit" :disabled="!answers[cur.id]" class="ok">查看结果</button>
      </div>
    </div>

    <div v-if="step === 'result'" class="card">
      <span class="cat">🎉</span>
      <h3>{{ catName }} 的性格</h3>
      <h2 class="type">{{ result?.personality_name }}</h2>
      <p>{{ result?.description }}</p>
      <div class="advice"><h4>💡 喂养建议</h4><p>{{ result?.advice }}</p></div>
      <button class="btn" @click="step = 'input'; idx = 0; answers = {}; result = null">重新测试</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'

const catName = ref('')
const step = ref('input')
const questions = ref([])
const idx = ref(0)
const answers = ref({})
const result = ref(null)
const cur = computed(() => questions.value[idx.value])

const submit = async () => {
  try { result.value = (await api.post('/test-results/calculate/', { cat_name: catName.value, answers: answers.value })).data; step.value = 'result' }
  catch (e) { alert('提交失败') }
}

onMounted(async () => { try { questions.value = (await api.get('/test-questions/')).data } catch (e) { } })
</script>

<style scoped>
.page { padding: 16px; }
h2 { font-size: 22px; }
.sub { color: #999; font-size: 13px; margin-bottom: 16px; }
.card { background: #fff; border-radius: 16px; padding: 24px 20px; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }
.cat { font-size: 52px; display: block; margin-bottom: 12px; }
.card h3 { font-size: 18px; margin-bottom: 8px; }
.card > p { color: #666; font-size: 13px; line-height: 1.5; margin-bottom: 18px; }
.card input { width: 100%; padding: 12px; border: 1px solid #e0e0e0; border-radius: 10px; font-size: 15px; text-align: center; margin-bottom: 16px; }
.btn { width: 100%; padding: 12px; background: linear-gradient(135deg, #CE93D8, #9C27B0); border: none; border-radius: 10px; color: #fff; font-size: 15px; cursor: pointer; }
.btn:disabled { opacity: 0.5; }
.bar { height: 5px; background: #f0f0f0; border-radius: 3px; margin-bottom: 14px; overflow: hidden; }
.bar div { height: 100%; background: linear-gradient(90deg, #CE93D8, #9C27B0); transition: width .3s; }
.num { font-size: 12px; color: #999; }
.q { font-size: 17px; margin: 12px 0 20px; text-align: left; }
.opt { width: 100%; padding: 12px 14px; border: 2px solid #e0e0e0; border-radius: 10px; background: #fff; font-size: 14px; text-align: left; margin-bottom: 10px; cursor: pointer; }
.opt.sel { border-color: #9C27B0; background: #F3E5F5; }
.nav { display: flex; gap: 10px; }
.nav button { flex: 1; padding: 10px; border-radius: 10px; font-size: 14px; cursor: pointer; background: #f5f5f5; border: none; }
.nav button.ok { background: linear-gradient(135deg, #CE93D8, #9C27B0); color: #fff; }
.type { font-size: 26px; color: #9C27B0; margin: 6px 0 12px; }
.advice { background: #FFF3E0; border-radius: 10px; padding: 14px; margin: 14px 0; text-align: left; }
.advice h4 { font-size: 13px; color: #FF9800; margin-bottom: 6px; }
.advice p { font-size: 13px; color: #666; line-height: 1.5; }
</style>

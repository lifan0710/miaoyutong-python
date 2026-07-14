<template>
  <div class="page">
    <div class="hd">
      <h2>互动游戏 🎮</h2>
      <p class="sub">和猫咪一起玩耍，增进感情！</p>
    </div>

    <!-- 激光逗猫 -->
    <div class="card">
      <div class="game-hd">
        <div class="game-title">
          <span class="dot-icon">🔴</span>
          <div>
            <h3>激光逗猫</h3>
            <p>把手机放在地上，让猫咪追红点！</p>
          </div>
        </div>
        <div class="game-meta">
          <div>得分</div>
          <div class="score">{{ laser.score }}</div>
          <div>时间</div>
          <div class="time">{{ laser.timeLeft }}s</div>
        </div>
      </div>
      <div ref="laserBox" class="laser-box">
        <div v-if="laser.phase === 'idle'" class="overlay">
          <button class="btn btn-red" @click="startLaser">▶ 开始游戏</button>
        </div>
        <div v-else-if="laser.phase === 'over'" class="overlay">
          <div class="over-title">🎉 游戏结束！</div>
          <div class="over-desc">猫咪抓到了 {{ laser.score }} 个红点</div>
          <button class="btn btn-red" @click="startLaser">再来一局</button>
        </div>
        <div
          v-else
          class="laser-dot"
          :style="{ left: laser.x + 'px', top: laser.y + 'px' }"
          @click.stop="catchDot"
        />
      </div>
    </div>

    <!-- 猫咪反应测试 -->
    <div class="card">
      <div class="game-title">
        <span class="fish-icon">🐟</span>
        <div>
          <h3>猫咪反应测试</h3>
          <p>看到小鱼出现就点击！测测你的猫咪反应力</p>
        </div>
      </div>
      <div class="react-box" @click="handleReactClick">
        <div v-if="react.phase === 'idle' || react.phase === 'early'" class="react-center">
          <div v-if="react.phase === 'early'" class="early">太早了！再试一次~</div>
          <button class="btn btn-blue" @click.stop="startReact">🐾 开始测试</button>
        </div>
        <div v-else-if="react.phase === 'done'" class="react-center">
          <div class="react-emoji">{{ react.emoji }}</div>
          <div class="react-ms">{{ react.ms }}ms</div>
          <div class="react-text">{{ react.text }}</div>
          <button class="btn btn-blue" @click.stop="startReact">再测一次</button>
        </div>
        <div v-else-if="react.phase === 'ready'" class="fish-here">🐟 点我！</div>
        <div v-else class="react-wait">等待小鱼出现…</div>
      </div>
    </div>

    <!-- 互动贴士 -->
    <div class="tips">
      <h4>🐾 互动贴士</h4>
      <ul>
        <li>每次游戏时间控制在10-15分钟</li>
        <li>观察猫咪精力，疲惫时及时停止</li>
        <li>游戏后给予零食奖励，建立正反馈</li>
        <li>把手机放在地上，让猫咪追逐屏幕上的红点</li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onBeforeUnmount } from 'vue'

const laserBox = ref(null)
const laser = reactive({ phase: 'idle', score: 0, timeLeft: 30, x: 0, y: 0 })
let laserTimer = null
let moveTimer = null

const startLaser = () => {
  clearInterval(laserTimer)
  clearInterval(moveTimer)
  laser.phase = 'playing'
  laser.score = 0
  laser.timeLeft = 30
  moveDot()
  moveTimer = setInterval(moveDot, 800)
  laserTimer = setInterval(() => {
    laser.timeLeft--
    if (laser.timeLeft <= 0) stopLaser()
  }, 1000)
}

const stopLaser = () => {
  clearInterval(laserTimer)
  clearInterval(moveTimer)
  laser.phase = 'over'
}

const moveDot = () => {
  const box = laserBox.value
  if (!box) return
  const size = 32
  const maxW = box.clientWidth - size
  const maxH = box.clientHeight - size
  laser.x = Math.max(0, Math.floor(Math.random() * maxW))
  laser.y = Math.max(0, Math.floor(Math.random() * maxH))
}

const catchDot = () => {
  if (laser.phase !== 'playing') return
  laser.score++
  moveDot()
}

const react = reactive({ phase: 'idle', ms: 0, text: '', emoji: '' })
let reactTimeout = null
let reactStart = 0

const startReact = () => {
  clearTimeout(reactTimeout)
  react.phase = 'waiting'
  const delay = 1500 + Math.random() * 2500
  reactTimeout = setTimeout(() => {
    react.phase = 'ready'
    reactStart = Date.now()
  }, delay)
}

const handleReactClick = () => {
  if (react.phase === 'waiting') {
    clearTimeout(reactTimeout)
    react.phase = 'early'
  } else if (react.phase === 'ready') {
    const ms = Date.now() - reactStart
    react.ms = ms
    react.phase = 'done'
    if (ms < 200) { react.text = '闪电猫！'; react.emoji = '⚡' }
    else if (ms < 400) { react.text = '反应超快'; react.emoji = '🚀' }
    else if (ms < 600) { react.text = '还不错~'; react.emoji = '😺' }
    else if (ms < 800) { react.text = '慢悠悠的小懒猫~'; react.emoji = '😴' }
    else { react.text = '睡着了吗~'; react.emoji = '💤' }
  }
}

onBeforeUnmount(() => {
  clearInterval(laserTimer)
  clearInterval(moveTimer)
  clearTimeout(reactTimeout)
})
</script>

<style scoped>
.page { padding: 16px; padding-bottom: 80px; }
.hd { margin-bottom: 16px; }
.hd h2 { font-size: 24px; }
.sub { color: #999; font-size: 13px; }

.card {
  background: #fff; border-radius: 16px; padding: 16px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05); margin-bottom: 16px;
}
.game-hd {
  display: flex; justify-content: space-between; align-items: flex-start;
  margin-bottom: 12px;
}
.game-title { display: flex; gap: 10px; align-items: flex-start; }
.game-title h3 { font-size: 16px; }
.game-title p { font-size: 12px; color: #999; margin-top: 2px; }
.dot-icon { font-size: 22px; }
.fish-icon { font-size: 22px; }
.game-meta { text-align: right; font-size: 12px; color: #999; }
.game-meta .score { font-size: 22px; color: #FF9800; font-weight: 700; }
.game-meta .time { font-size: 18px; color: #555; font-weight: 600; }

.laser-box {
  position: relative; width: 100%; height: 220px;
  background: #1a1f2e; border-radius: 14px; overflow: hidden;
}
.overlay {
  position: absolute; inset: 0;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  color: #fff; text-align: center;
}
.over-title { font-size: 20px; font-weight: 700; margin-bottom: 6px; }
.over-desc { font-size: 14px; opacity: 0.85; margin-bottom: 16px; }
.laser-dot {
  position: absolute; width: 32px; height: 32px;
  background: radial-gradient(circle, #ff5252 30%, #d32f2f 70%);
  border-radius: 50%; box-shadow: 0 0 12px #ff5252;
  transition: all 0.15s ease;
}

.react-box {
  position: relative; width: 100%; height: 180px;
  background: #f8f8f8; border-radius: 14px;
  display: flex; align-items: center; justify-content: center;
  text-align: center;
}
.react-center { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.early { color: #e53935; font-size: 15px; }
.react-wait { color: #999; font-size: 14px; }
.fish-here { font-size: 48px; cursor: pointer; animation: pop 0.3s ease; }
@keyframes pop { from { transform: scale(0.5); opacity: 0; } to { transform: scale(1); opacity: 1; } }
.react-emoji { font-size: 40px; }
.react-ms { font-size: 32px; color: #9C27B0; font-weight: 700; }
.react-text { color: #666; font-size: 14px; margin-bottom: 6px; }

.btn { padding: 10px 24px; border-radius: 24px; border: none; font-size: 15px; color: #fff; cursor: pointer; }
.btn-red { background: #ff5252; }
.btn-blue { background: #448aff; }

.tips { background: #FFF0F5; border-radius: 14px; padding: 16px; }
.tips h4 { font-size: 15px; color: #E91E63; margin-bottom: 10px; }
.tips ul { padding-left: 16px; }
.tips li { font-size: 13px; color: #C2185B; line-height: 1.8; }
</style>

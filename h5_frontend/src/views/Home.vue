<template>
  <div class="home">
    <div class="header">
      <h1>喵语通</h1>
      <p class="sub">MEOW TRANSLATOR</p>
      <span class="cat">🐱</span>
      <p>喵星翻译官为您服务 ✨</p>
    </div>
    <div class="grid">
      <router-link to="/cat-audio" class="card" style="background:linear-gradient(135deg,#FFD54F,#FFB300)">
        <span class="icon">🔊</span>
        <h3>猫语音频</h3>
        <p>8种猫咪声波</p>
      </router-link>
      <router-link to="/game" class="card" style="background:linear-gradient(135deg,#F48FB1,#E91E63)">
        <span class="icon">🎮</span>
        <h3>互动游戏</h3>
        <p>激光逗猫、反应测试</p>
      </router-link>
      <router-link to="/test" class="card" style="background:linear-gradient(135deg,#CE93D8,#9C27B0)">
        <span class="icon">🧠</span>
        <h3>性格测试</h3>
        <p>8道题测性格</p>
      </router-link>
      <router-link to="/profile" class="card" style="background:linear-gradient(135deg,#4DB6AC,#009688)">
        <span class="icon">🐱</span>
        <h3>猫咪档案</h3>
        <p>专属档案</p>
      </router-link>
      <router-link to="/analysis" class="card" style="background:linear-gradient(135deg,#64B5F6,#1976D2)">
        <span class="icon">🎙️</span>
        <h3>猫语分析仪</h3>
        <p>AI 解读猫咪情绪</p>
      </router-link>
      <router-link to="/community" class="card" style="background:linear-gradient(135deg,#F48FB1,#E91E63)">
        <span class="icon">👥</span>
        <h3>猫友社区</h3>
        <p>交流分享</p>
      </router-link>
    </div>
    <div class="tip">
      <p class="tip-title">💡 你知道吗？</p>
      <p>猫咪之间很少用叫声交流，"喵"其实是猫咪专门为人类发明的语言！</p>
    </div>
  </div>
</template>

<style scoped>
.home { padding: 16px; }
.header { text-align: center; padding: 16px 0 24px; }
.header h1 { font-size: 30px; color: #FF9800; }
.sub { font-size: 12px; color: #999; letter-spacing: 2px; }
.cat { font-size: 56px; display: block; margin: 12px 0; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 16px; }
.card { border-radius: 16px; padding: 20px 14px; color: #fff; text-decoration: none; box-shadow: 0 4px 12px rgba(0,0,0,0.1); display: block; }
.icon { font-size: 28px; display: block; margin-bottom: 8px; }
.card h3 { font-size: 15px; margin-bottom: 4px; }
.card p { font-size: 11px; opacity: 0.85; }
.tip { background: #fff; border-radius: 12px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }
.tip-title { font-size: 13px; color: #FF9800; margin-bottom: 6px; }
.tip p:last-child { font-size: 12px; color: #666; line-height: 1.6; }
</style>

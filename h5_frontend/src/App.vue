<template>
  <div id="app">
    <router-view v-slot="{ Component }">
      <keep-alive>
        <component :is="Component" />
      </keep-alive>
    </router-view>
    <nav class="tabbar">
      <router-link to="/" class="tab" active-class="tab-active" exact>
        <span class="tab-icon">🏠</span>
        <span class="tab-text">首页</span>
      </router-link>
      <router-link to="/analysis" class="tab" active-class="tab-active">
        <span class="tab-icon">🎙️</span>
        <span class="tab-text">分析</span>
      </router-link>
      <router-link to="/cat-audio" class="tab" active-class="tab-active">
        <span class="tab-icon">🔊</span>
        <span class="tab-text">猫语</span>
      </router-link>
      <router-link to="/community" class="tab" active-class="tab-active">
        <span class="tab-icon">👥</span>
        <span class="tab-text">社区</span>
      </router-link>
      <router-link to="/profile" class="tab" active-class="tab-active">
        <span class="tab-icon">🐱</span>
        <span class="tab-text">档案</span>
      </router-link>
    </nav>
  </div>
</template>

<script setup>
</script>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: #FFFDF5; color: #333; }
#app { max-width: 500px; margin: 0 auto; min-height: 100vh; padding-bottom: 64px; }
.tabbar { position: fixed; bottom: 0; left: 50%; transform: translateX(-50%); width: 100%; max-width: 500px; height: 56px; background: #fff; display: flex; justify-content: space-around; align-items: center; box-shadow: 0 -2px 10px rgba(0,0,0,0.06); z-index: 100; }
.tab { display: flex; flex-direction: column; align-items: center; text-decoration: none; color: #999; font-size: 10px; gap: 2px; padding: 4px 8px; }
.tab-active { color: #FF9800; }
.tab-icon { font-size: 22px; }
.tab-text { font-size: 10px; }
</style>

Page({
  data: {
    laser: { phase: 'idle', score: 0, timeLeft: 30, x: 200, y: 150 },
    react: { phase: 'idle', ms: 0, text: '', emoji: '' }
  },

  onShow() {
    if (typeof this.getTabBar === 'function' && this.getTabBar()) {
      this.getTabBar().setData({ selected: 0 })
    }
  },

  onUnload() {
    this.clearLaser()
    this.clearReact()
  },

  // 激光逗猫
  startLaser() {
    this.clearLaser()
    this.setData({
      'laser.phase': 'playing',
      'laser.score': 0,
      'laser.timeLeft': 30
    })
    this.moveDot()
    this.laserMoveTimer = setInterval(() => this.moveDot(), 800)
    this.laserTimer = setInterval(() => {
      const t = this.data.laser.timeLeft - 1
      this.setData({ 'laser.timeLeft': t })
      if (t <= 0) this.stopLaser()
    }, 1000)
  },

  stopLaser() {
    this.clearLaser()
    this.setData({ 'laser.phase': 'over' })
  },

  moveDot() {
    const maxW = 600
    const maxH = 340
    this.setData({
      'laser.x': Math.floor(Math.random() * maxW),
      'laser.y': Math.floor(Math.random() * maxH)
    })
  },

  catchDot() {
    if (this.data.laser.phase !== 'playing') return
    this.setData({ 'laser.score': this.data.laser.score + 1 })
    this.moveDot()
  },

  clearLaser() {
    if (this.laserTimer) clearInterval(this.laserTimer)
    if (this.laserMoveTimer) clearInterval(this.laserMoveTimer)
    this.laserTimer = null
    this.laserMoveTimer = null
  },

  // 反应测试
  startReact() {
    this.clearReact()
    this.setData({
      'react.phase': 'waiting',
      'react.ms': 0,
      'react.text': '',
      'react.emoji': ''
    })
    const delay = 1500 + Math.random() * 2500
    this.reactTimeout = setTimeout(() => {
      this.reactStart = Date.now()
      this.setData({ 'react.phase': 'ready' })
    }, delay)
  },

  handleReactClick() {
    const phase = this.data.react.phase
    if (phase === 'waiting') {
      this.clearReact()
      this.setData({ 'react.phase': 'early' })
    } else if (phase === 'ready') {
      const ms = Date.now() - this.reactStart
      let text = '', emoji = ''
      if (ms < 200) { text = '闪电猫！'; emoji = '⚡' }
      else if (ms < 400) { text = '反应超快'; emoji = '🚀' }
      else if (ms < 600) { text = '还不错~'; emoji = '😺' }
      else if (ms < 800) { text = '慢悠悠的小懒猫~'; emoji = '😴' }
      else { text = '睡着了吗~'; emoji = '💤' }
      this.setData({
        'react.phase': 'done',
        'react.ms': ms,
        'react.text': text,
        'react.emoji': emoji
      })
    }
  },

  clearReact() {
    if (this.reactTimeout) clearTimeout(this.reactTimeout)
    this.reactTimeout = null
    this.reactStart = 0
  }
})

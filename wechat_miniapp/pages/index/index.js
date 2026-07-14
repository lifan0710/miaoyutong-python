Page({
  onShow() {
    if (typeof this.getTabBar === 'function' && this.getTabBar()) {
      this.getTabBar().setData({ selected: 0 })
    }
  },
  goAudio() { wx.switchTab({ url: '/pages/audio/index' }) },
  goGame() { wx.navigateTo({ url: '/pages/game/index' }) },
  goTest() { wx.navigateTo({ url: '/pages/test/index' }) },
  goProfile() { wx.switchTab({ url: '/pages/profile/index' }) },
  goAnalysis() { wx.switchTab({ url: '/pages/analysis/index' }) },
  goCommunity() { wx.switchTab({ url: '/pages/community/index' }) }
})

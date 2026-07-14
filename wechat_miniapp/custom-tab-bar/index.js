Component({
  data: {
    selected: 0,
    list: [
      { pagePath: '/pages/index/index', text: '首页', icon: '🏠' },
      { pagePath: '/pages/analysis/index', text: '分析', icon: '📊' },
      { pagePath: '/pages/audio/index', text: '猫语', icon: '🔊' },
      { pagePath: '/pages/community/index', text: '社区', icon: '👥' },
      { pagePath: '/pages/profile/index', text: '档案', icon: '🐱' }
    ]
  },
  methods: {
    switchTab(e) {
      const { index, path } = e.currentTarget.dataset
      wx.switchTab({ url: path })
      this.setData({ selected: index })
    }
  }
})

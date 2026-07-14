const api = require('../../utils/api')

Page({
  data: { recording: false, loading: false, result: null },
  onShow() {
    if (typeof this.getTabBar === 'function' && this.getTabBar()) {
      this.getTabBar().setData({ selected: 1 })
    }
  },
  analyze() {
    if (this.data.loading) return
    this.setData({ recording: true, loading: true })
    setTimeout(() => {
      api.post('/analysis-records/analyze/', { waveform: Array.from({ length: 50 }, () => Math.random() * 100) })
        .then(data => this.setData({ result: data }))
        .catch(() => wx.showToast({ title: '分析失败', icon: 'none' }))
        .finally(() => this.setData({ recording: false, loading: false }))
    }, 2000)
  }
})

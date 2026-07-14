const api = require('../../utils/api')
const tabs = [
  { key: 'all', label: '全部' }, { key: 'need', label: '需求类' },
  { key: 'emotion', label: '情绪类' }, { key: 'behavior', label: '行为类' }, { key: 'social', label: '社交类' },
]
const bg = { need: '#FFF3E0', emotion: '#FCE4EC', behavior: '#E3F2FD', social: '#E8F5E9' }
const lb = { need: '需求类', emotion: '情绪类', behavior: '行为类', social: '社交类' }

Page({
  data: { audios: [], filtered: [], tab: 'all', tabs, bg, lb, loading: false, error: '' },
  onShow() {
    if (typeof this.getTabBar === 'function' && this.getTabBar()) {
      this.getTabBar().setData({ selected: 2 })
    }
    this.loadAudios()
  },
  loadAudios() {
    this.setData({ loading: true, error: '' })
    api.get('/cat-audios/')
      .then(data => {
        const list = Array.isArray(data) ? data : (data.results || [])
        this.setData({ audios: list, loading: false }, () => this.filter())
      })
      .catch(err => {
        console.error('猫语音频加载失败', err)
        this.setData({ loading: false, error: '音频加载失败，请检查网络或后端服务' })
        wx.showToast({ title: '音频加载失败', icon: 'none' })
      })
  },
  switchTab(e) {
    const tab = e.currentTarget.dataset.key
    this.setData({ tab }, () => this.filter())
  },
  filter() {
    const { audios, tab } = this.data
    const filtered = tab === 'all' ? audios : audios.filter(a => a.category === tab)
    this.setData({ filtered })
  },
  play(e) {
    const item = e.currentTarget.dataset.item
    if (!item.audio_file) {
      wx.showToast({ title: '暂无音频文件', icon: 'none' })
      return
    }
    const innerAudioContext = wx.createInnerAudioContext()
    innerAudioContext.src = item.audio_file
    innerAudioContext.play()
    innerAudioContext.onError(() => {
      wx.showToast({ title: '播放失败', icon: 'none' })
    })
  }
})

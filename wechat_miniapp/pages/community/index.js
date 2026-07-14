const app = getApp()

Page({
  data: { posts: [], show: false, form: { title: '', content: '' } },
  onShow() {
    this.fetch()
    if (typeof this.getTabBar === 'function' && this.getTabBar()) {
      this.getTabBar().setData({ selected: 3 })
    }
  },
  fetch() { app.get('/community-posts/').then(data => this.setData({ posts: data })).catch(() => {}) },
  like(e) {
    const id = e.currentTarget.dataset.id
    app.post(`/community-posts/${id}/like/`).then(() => {
      const posts = this.data.posts.map(p => p.id === id ? { ...p, likes_count: p.likes_count + 1 } : p)
      this.setData({ posts })
    }).catch(() => {})
  },
  toggleModal() {
    if (!app.isLoggedIn()) {
      wx.navigateTo({ url: '/pages/login/index' })
      return
    }
    this.setData({ show: !this.data.show })
  },
  inputTitle(e) { this.setData({ 'form.title': e.detail.value }) },
  inputContent(e) { this.setData({ 'form.content': e.detail.value }) },
  submit() {
    const { form } = this.data
    if (!form.title || !form.content) return wx.showToast({ title: '请填写完整', icon: 'none' })
    app.post('/community-posts/', form).then(() => {
      this.setData({ show: false, form: { title: '', content: '' } })
      this.fetch()
    }).catch(() => {
      wx.showToast({ title: '发布失败，请登录后再试', icon: 'none' })
    })
  }
})

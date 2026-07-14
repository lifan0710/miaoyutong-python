const app = getApp()

Page({
  data: {
    mode: 'login',
    tab: 'password',
    phone: '',
    password: '',
    code: '',
    countdown: 0,
    loading: false,
  },

  switchTab(e) { this.setData({ tab: e.currentTarget.dataset.tab }) },
  toRegister() { this.setData({ mode: 'register', tab: 'password' }) },
  toLogin() { this.setData({ mode: 'login', tab: 'password' }) },
  inputPhone(e) { this.setData({ phone: e.detail.value }) },
  inputPassword(e) { this.setData({ password: e.detail.value }) },
  inputCode(e) { this.setData({ code: e.detail.value }) },

  sendSms() {
    const phone = this.data.phone
    if (!/^1\d{10}$/.test(phone)) return wx.showToast({ title: '请输入正确的手机号', icon: 'none' })
    this.setData({ loading: true })
    app.request('/auth/send-sms/', 'POST', { phone }).then(res => {
      wx.showToast({ title: '验证码已发送' + (res.code ? '（' + res.code + '）' : '') , icon: 'none', duration: 3000 })
      this.setData({ countdown: 60 })
      const timer = setInterval(() => {
        const remain = this.data.countdown - 1
        this.setData({ countdown: remain })
        if (remain <= 0) clearInterval(timer)
      }, 1000)
    }).catch(() => {
      wx.showToast({ title: '发送失败', icon: 'none' })
    }).finally(() => this.setData({ loading: false }))
  },

  passwordLogin() {
    const { phone, password } = this.data
    if (!phone || !password) return wx.showToast({ title: '请输入手机号和密码', icon: 'none' })
    this.doLogin('/auth/login/', { phone, password })
  },

  smsLogin() {
    const { phone, code } = this.data
    if (!phone || !code) return wx.showToast({ title: '请输入手机号和验证码', icon: 'none' })
    this.doLogin('/auth/sms-login/', { phone, code })
  },

  register() {
    const { phone, password, code } = this.data
    if (!phone || !password || !code) return wx.showToast({ title: '请填写完整信息', icon: 'none' })
    if (password.length < 6) return wx.showToast({ title: '密码至少6位', icon: 'none' })
    this.doLogin('/auth/register/', { phone, password, code })
  },

  doLogin(url, data) {
    this.setData({ loading: true })
    app.request(url, 'POST', data).then(res => {
      app.saveAuth(res.tokens.access, res.user)
      wx.showToast({ title: '登录成功', icon: 'success' })
      setTimeout(() => wx.switchTab({ url: '/pages/profile/index' }), 800)
    }).catch(err => {
      wx.showToast({ title: '登录失败', icon: 'none' })
    }).finally(() => this.setData({ loading: false }))
  }
})

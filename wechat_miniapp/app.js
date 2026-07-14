const BASE = 'http://192.168.1.3:8000/api'

App({
  globalData: {
    apiBase: BASE,
    token: '',
    user: null
  },

  onLaunch() {
    const token = wx.getStorageSync('token')
    const user = wx.getStorageSync('user')
    if (token && user) {
      this.globalData.token = token
      try { this.globalData.user = JSON.parse(user) } catch { this.clearAuth() }
    }
  },

  request(url, method = 'GET', data) {
    const header = { 'Content-Type': 'application/json' }
    if (this.globalData.token) {
      header['Authorization'] = 'Bearer ' + this.globalData.token
    }
    return new Promise((resolve, reject) => {
      wx.request({
        url: BASE + url,
        method,
        data,
        header,
        success: (res) => {
          if (res.statusCode >= 200 && res.statusCode < 300) {
            resolve(res.data)
          } else if (res.statusCode === 401) {
            this.clearAuth()
            reject(res)
          } else {
            reject(res)
          }
        },
        fail: reject
      })
    })
  },

  get(url) { return this.request(url) },
  post(url, data) { return this.request(url, 'POST', data) },
  put(url, data) { return this.request(url, 'PUT', data) },

  saveAuth(token, user) {
    this.globalData.token = token
    this.globalData.user = user
    wx.setStorageSync('token', token)
    wx.setStorageSync('user', JSON.stringify(user))
  },

  clearAuth() {
    this.globalData.token = ''
    this.globalData.user = null
    wx.removeStorageSync('token')
    wx.removeStorageSync('user')
  },

  isLoggedIn() {
    return !!this.globalData.token
  }
})

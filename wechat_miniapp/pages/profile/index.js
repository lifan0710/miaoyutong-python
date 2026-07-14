const app = getApp()

Page({
  data: {
    profiles: [],
    breeds: [],
    colors: [],
    breedIndex: null,
    colorIndex: null,
    selectedBreedName: '',
    selectedColorName: '',
    genders: ['未知', '公', '母'],
    genderIndex: 0,
    selectedGender: '未知',
    showForm: false,
    avatarTempPath: '',
    form: {
      name: '',
      breed_id: null,
      color_id: null,
      gender: 'unknown',
      birthday: '',
      age: '',
      weight: '',
      dietary_preference: '',
      notes: '',
      avatar: ''
    },
  },

  onShow() {
    this.setData({
      isLogin: app.isLoggedIn(),
      user: app.globalData.user,
    })
    this.load()
    this.loadDicts()
    if (typeof this.getTabBar === 'function' && this.getTabBar()) {
      this.getTabBar().setData({ selected: 4 })
    }
  },

  load() {
    app.get('/cat-profiles/').then(data => {
      const base = app.globalData.apiBase.replace('/api', '')
      const profiles = (data || []).map(p => ({
        ...p,
        avatar_url: p.avatar ? base + p.avatar : ''
      }))
      this.setData({ profiles })
    }).catch(() => {})
  },

  loadDicts() {
    app.get('/cat-breeds/').then(data => this.setData({ breeds: data })).catch(() => {})
    app.get('/cat-colors/').then(data => this.setData({ colors: data })).catch(() => {})
  },

  onBreedChange(e) {
    const index = parseInt(e.detail.value)
    const breed = this.data.breeds[index]
    this.setData({
      breedIndex: index,
      selectedBreedName: breed ? breed.name : '',
      'form.breed_id': breed ? breed.id : null,
    })
  },

  onColorChange(e) {
    const index = parseInt(e.detail.value)
    const color = this.data.colors[index]
    this.setData({
      colorIndex: index,
      selectedColorName: color ? color.name : '',
      'form.color_id': color ? color.id : null,
    })
  },

  onGenderChange(e) {
    const index = parseInt(e.detail.value)
    const genderMap = { 0: 'unknown', 1: 'male', 2: 'female' }
    const genderLabel = this.data.genders[index]
    this.setData({
      genderIndex: index,
      selectedGender: genderLabel,
      'form.gender': genderMap[index] || 'unknown',
    })
  },

  onBirthdayChange(e) {
    this.setData({ 'form.birthday': e.detail.value })
  },

  chooseAvatar() {
    wx.chooseMedia({
      count: 1,
      mediaType: ['image'],
      sourceType: ['album', 'camera'],
      success: (res) => {
        const tempPath = res.tempFiles[0].tempFilePath
        this.setData({ avatarTempPath: tempPath })
      },
      fail: () => {
        wx.showToast({ title: '选择图片失败', icon: 'none' })
      }
    })
  },

  resetForm() {
    this.setData({
      breedIndex: null,
      colorIndex: null,
      selectedBreedName: '',
      selectedColorName: '',
      genderIndex: 0,
      selectedGender: '未知',
      avatarTempPath: '',
      form: {
        name: '',
        breed_id: null,
        color_id: null,
        gender: 'unknown',
        birthday: '',
        age: '',
        weight: '',
        dietary_preference: '',
        notes: '',
        avatar: ''
      },
    })
  },

  toggleForm() {
    if (!app.isLoggedIn()) {
      wx.navigateTo({ url: '/pages/login/index' })
      return
    }
    if (this.data.showForm) {
      this.setData({ showForm: false })
    } else {
      this.resetForm()
      this.setData({ showForm: true })
    }
  },

  input(e) {
    const f = e.currentTarget.dataset.field
    this.setData({ ['form.' + f]: e.detail.value })
  },

  uploadAvatar(profileId) {
    return new Promise((resolve, reject) => {
      if (!this.data.avatarTempPath) return resolve()
      const uploadUrl = app.globalData.apiBase.replace('/api', '') + `/api/cat-profiles/${profileId}/upload_avatar/`
      wx.uploadFile({
        url: uploadUrl,
        filePath: this.data.avatarTempPath,
        name: 'avatar',
        header: {
          'Authorization': 'Bearer ' + app.globalData.token
        },
        success: (res) => {
          if (res.statusCode >= 200 && res.statusCode < 300) {
            resolve(JSON.parse(res.data))
          } else {
            reject(res)
          }
        },
        fail: reject
      })
    })
  },

  save() {
    const f = this.data.form
    if (!f.name) return wx.showToast({ title: '请输入猫咪名字', icon: 'none' })

    const payload = {
      name: f.name,
      breed_id: f.breed_id || null,
      color_id: f.color_id || null,
      gender: f.gender,
      birthday: f.birthday || null,
      age: parseFloat(f.age) || null,
      weight: parseFloat(f.weight) || null,
      dietary_preference: f.dietary_preference,
      notes: f.notes,
    }

    app.post('/cat-profiles/', payload).then((data) => {
      const profileId = data.id
      if (this.data.avatarTempPath && profileId) {
        return this.uploadAvatar(profileId).then(() => data).catch(() => data)
      }
      return data
    }).then(() => {
      this.setData({ showForm: false })
      this.resetForm()
      this.load()
      wx.showToast({ title: '添加成功', icon: 'success' })
    }).catch(() => {
      wx.showToast({ title: '创建失败，请先登录', icon: 'none' })
    })
  },

  bindProfile(e) {
    const id = e.currentTarget.dataset.id
    app.post(`/cat-profiles/${id}/bind/`).then(() => {
      wx.showToast({ title: '绑定成功', icon: 'success' })
      this.load()
    }).catch(() => {
      wx.showToast({ title: '绑定失败', icon: 'none' })
    })
  },

  unbindProfile(e) {
    const id = e.currentTarget.dataset.id
    app.post(`/cat-profiles/${id}/unbind/`).then(() => {
      wx.showToast({ title: '已解除绑定', icon: 'success' })
      this.load()
    }).catch(() => {
      wx.showToast({ title: '解除绑定失败', icon: 'none' })
    })
  },

  goLogin() {
    wx.navigateTo({ url: '/pages/login/index' })
  },

  logout() {
    app.clearAuth()
    this.setData({ isLogin: false, user: null })
    this.load()
    wx.showToast({ title: '已退出登录', icon: 'none' })
  },

  goTest() {
    wx.navigateTo({ url: '/pages/test/index' })
  }
})

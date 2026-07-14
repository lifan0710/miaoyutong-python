const api = require('../../utils/api')

Page({
  data: { step: 'input', catName: '', questions: [], idx: 0, answers: {}, result: null, cur: null },
  inputName(e) { this.setData({ catName: e.detail.value }) },
  start() { if (this.data.catName) this.setData({ step: 'quiz' }) },
  select(e) {
    const id = e.currentTarget.dataset.id
    const key = 'answers.' + this.data.cur.id
    this.setData({ [key]: id })
  },
  prev() { if (this.data.idx > 0) this.setData({ idx: this.data.idx - 1, cur: this.data.questions[this.data.idx - 1] }) },
  next() {
    if (this.data.idx < this.data.questions.length - 1) this.setData({ idx: this.data.idx + 1, cur: this.data.questions[this.data.idx + 1] })
  },
  submit() {
    api.post('/test-results/calculate/', { cat_name: this.data.catName, answers: this.data.answers })
      .then(data => this.setData({ result: data, step: 'result' }))
      .catch(() => wx.showToast({ title: '提交失败', icon: 'none' }))
  },
  reset() { this.setData({ step: 'input', idx: 0, answers: {}, result: null }) },
  onLoad() {
    api.get('/test-questions/').then(data => this.setData({ questions: data, cur: data[0] })).catch(() => {})
  }
})

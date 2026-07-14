import { reactive, computed } from 'vue'
import api from '../api'

const TOKEN_KEY = 'meow_token'
const USER_KEY = 'meow_user'

const state = reactive({
  user: null,
  token: null,
  ready: false,
})

export function useAuth() {
  const isLoggedIn = computed(() => !!state.token && !!state.user)

  function init() {
    const token = localStorage.getItem(TOKEN_KEY)
    const user = localStorage.getItem(USER_KEY)
    if (token && user) {
      try {
        state.token = token
        state.user = JSON.parse(user)
        api.defaults.headers.common['Authorization'] = `Bearer ${token}`
      } catch {
        clear()
      }
    }
    state.ready = true
  }

  function save(token, user) {
    state.token = token
    state.user = user
    localStorage.setItem(TOKEN_KEY, token)
    localStorage.setItem(USER_KEY, JSON.stringify(user))
    api.defaults.headers.common['Authorization'] = `Bearer ${token}`
  }

  function clear() {
    state.token = null
    state.user = null
    localStorage.removeItem(TOKEN_KEY)
    localStorage.removeItem(USER_KEY)
    delete api.defaults.headers.common['Authorization']
  }

  async function login(phone, password) {
    const res = await api.post('/auth/login/', { phone, password })
    save(res.data.tokens.access, res.data.user)
    return res.data
  }

  async function smsLogin(phone, code) {
    const res = await api.post('/auth/sms-login/', { phone, code })
    save(res.data.tokens.access, res.data.user)
    return res.data
  }

  async function register(phone, password, code) {
    const res = await api.post('/auth/register/', { phone, password, code })
    save(res.data.tokens.access, res.data.user)
    return res.data
  }

  async function sendSms(phone) {
    const res = await api.post('/auth/send-sms/', { phone })
    return res.data
  }

  async function fetchProfile() {
    const res = await api.get('/user/profile/')
    state.user = res.data
    localStorage.setItem(USER_KEY, JSON.stringify(res.data))
    return res.data
  }

  function logout() {
    clear()
  }

  init()

  return { state, isLoggedIn, login, smsLogin, register, sendSms, fetchProfile, logout }
}

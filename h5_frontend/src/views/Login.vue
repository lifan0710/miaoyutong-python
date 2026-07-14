<template>
  <div class="login-page">
    <div class="logo">
      <span class="cat">🐱</span>
      <h1>喵语通</h1>
      <p>手机号登录，开启喵星之旅</p>
    </div>

    <!-- 登录 -->
    <div v-if="mode === 'login'" class="form">
      <div class="tabs">
        <span :class="{ active: tab === 'password' }" @click="tab = 'password'">密码登录</span>
        <span :class="{ active: tab === 'sms' }" @click="tab = 'sms'">验证码登录</span>
      </div>

      <input v-model="phone" placeholder="请输入手机号" type="tel" maxlength="11" />

      <div v-if="tab === 'password'">
        <input v-model="password" placeholder="请输入密码" type="password" />
        <button class="btn" @click="handlePasswordLogin" :disabled="loading">登 录</button>
      </div>

      <div v-if="tab === 'sms'">
        <div class="sms-row">
          <input v-model="smsCode" placeholder="请输入验证码" type="text" maxlength="6" />
          <button class="sms-btn" @click="sendCode" :disabled="countdown > 0">
            {{ countdown > 0 ? countdown + 's' : '获取验证码' }}
          </button>
        </div>
        <button class="btn" @click="handleSmsLogin" :disabled="loading">登 录</button>
      </div>

      <p class="switch">还没有账号？<span @click="mode = 'register'">立即注册</span></p>
    </div>

    <!-- 注册 -->
    <div v-if="mode === 'register'" class="form">
      <h3>注册新账号</h3>
      <input v-model="phone" placeholder="请输入手机号" type="tel" maxlength="11" />
      <input v-model="password" placeholder="设置密码（至少6位）" type="password" />
      <input v-model="smsCode" placeholder="请输入验证码" type="text" maxlength="6" />
      <button class="btn" @click="handleRegister" :disabled="loading">注 册</button>
      <p class="switch">已有账号？<span @click="mode = 'login'; tab = 'password'">去登录</span></p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '../stores/auth'

const router = useRouter()
const auth = useAuth()

const mode = ref('login')
const tab = ref('password')
const phone = ref('')
const password = ref('')
const smsCode = ref('')
const countdown = ref(0)
const loading = ref(false)

async function sendCode() {
  if (!/^1\d{10}$/.test(phone.value)) return alert('请输入正确的手机号')
  loading.value = true
  try {
    await auth.sendSms(phone.value)
    alert('验证码已发送（开发模式：查看控制台或输入888888万能码）')
    countdown.value = 60
    const timer = setInterval(() => { countdown.value--; if (countdown.value <= 0) clearInterval(timer) }, 1000)
  } catch (e) {
    alert('发送失败: ' + (e.response?.data?.phone || '未知错误'))
  }
  loading.value = false
}

async function handlePasswordLogin() {
  if (!phone.value || !password.value) return alert('请输入手机号和密码')
  loading.value = true
  try {
    await auth.login(phone.value, password.value)
    router.replace('/')
  } catch (e) {
    alert('登录失败: ' + (e.response?.data?.non_field_errors?.[0] || '请检查手机号和密码'))
  }
  loading.value = false
}

async function handleSmsLogin() {
  if (!phone.value || !smsCode.value) return alert('请输入手机号和验证码')
  loading.value = true
  try {
    await auth.smsLogin(phone.value, smsCode.value)
    router.replace('/')
  } catch (e) {
    alert('登录失败: ' + (e.response?.data?.non_field_errors?.[0] || '验证码错误'))
  }
  loading.value = false
}

async function handleRegister() {
  if (!phone.value || !password.value || !smsCode.value) return alert('请填写完整信息')
  if (password.value.length < 6) return alert('密码至少6位')
  loading.value = true
  try {
    await auth.register(phone.value, password.value, smsCode.value)
    router.replace('/')
  } catch (e) {
    alert('注册失败: ' + (e.response?.data?.phone?.[0] || e.response?.data?.non_field_errors?.[0] || '未知错误'))
  }
  loading.value = false
}
</script>

<style scoped>
.login-page { padding: 40px 24px; min-height: 100vh; display: flex; flex-direction: column; justify-content: center; }
.logo { text-align: center; margin-bottom: 32px; }
.cat { font-size: 64px; display: block; margin-bottom: 12px; }
.logo h1 { font-size: 28px; color: #FF9800; margin-bottom: 6px; }
.logo p { font-size: 13px; color: #999; }

.form { background: #fff; border-radius: 20px; padding: 28px 24px; box-shadow: 0 4px 20px rgba(0,0,0,0.06); }
.form h3 { font-size: 18px; text-align: center; margin-bottom: 20px; }
.tabs { display: flex; justify-content: center; gap: 24px; margin-bottom: 20px; }
.tabs span { font-size: 15px; color: #999; cursor: pointer; padding-bottom: 6px; }
.tabs span.active { color: #FF9800; border-bottom: 2px solid #FF9800; font-weight: 600; }

input { width: 100%; padding: 14px; border: 1px solid #e8e8e8; border-radius: 12px; font-size: 15px; margin-bottom: 14px; box-sizing: border-box; outline: none; }
input:focus { border-color: #FF9800; }

.sms-row { display: flex; gap: 10px; }
.sms-row input { flex: 1; }
.sms-btn { padding: 14px 12px; border: 1px solid #FF9800; border-radius: 12px; background: #fff; color: #FF9800; font-size: 13px; white-space: nowrap; cursor: pointer; }
.sms-btn:disabled { color: #ccc; border-color: #e0e0e0; }

.btn { width: 100%; padding: 14px; border: none; border-radius: 12px; background: linear-gradient(135deg, #FFD54F, #FF9800); color: #fff; font-size: 16px; font-weight: 600; cursor: pointer; margin-top: 8px; }
.btn:disabled { opacity: 0.6; }

.switch { text-align: center; font-size: 13px; color: #999; margin-top: 16px; }
.switch span { color: #FF9800; font-weight: 500; cursor: pointer; }
</style>

<template>
  <div class="page">
    <div class="hd">
      <h2>猫咪档案 🐱</h2>
      <span v-if="isLoggedIn" class="user-badge" @click="logout">👤 {{ state.user?.nickname || state.user?.phone }} ›</span>
      <router-link v-else to="/login" class="login-link">登录</router-link>
    </div>
    <p class="sub">记录猫咪信息，生成专属档案</p>

    <!-- 已登录：我的档案 -->
    <template v-if="isLoggedIn">
      <h3 class="section-title" v-if="myProfiles.length">我的猫咪</h3>
      <div v-for="p in myProfiles" :key="p.id" class="card owned">
        <img v-if="p.avatar" class="avatar" :src="avatarUrl(p.avatar)" alt="avatar" />
        <div v-else class="avatar">🐱</div>
        <div class="info">
          <h3>{{ p.name }} <span class="tag-mine">我的</span></h3>
          <p>{{ p.breed_name || '品种未知' }} · {{ p.color_name || '毛色未知' }} · {{ p.age || 0 }}岁 · {{ genderLabel(p.gender) }}</p>
        </div>
        <button class="unbind-btn" @click="unbind(p)">解除</button>
      </div>

      <button class="add" @click="openForm">+ 添加猫咪档案</button>
    </template>

    <!-- 未登录 -->
    <template v-if="!isLoggedIn">
      <div v-if="!profiles.length" class="empty"><span>🐱</span><p>还没有猫咪档案，快来创建吧</p></div>
      <div v-for="p in profiles" :key="p.id" class="card">
        <img v-if="p.avatar" class="avatar" :src="avatarUrl(p.avatar)" alt="avatar" />
        <div v-else class="avatar">🐱</div>
        <div class="info"><h3>{{ p.name }}</h3><p>{{ p.breed_name || '品种未知' }} · {{ p.color_name || '毛色未知' }} · {{ p.age || 0 }}岁 · {{ genderLabel(p.gender) }}</p></div>
      </div>
      <button class="add" @click="goLogin">登录后可创建档案</button>
    </template>

    <!-- 可绑定档案 -->
    <template v-if="isLoggedIn && bindableProfiles.length">
      <h3 class="section-title">可绑定的猫咪</h3>
      <div v-for="p in bindableProfiles" :key="p.id" class="card">
        <img v-if="p.avatar" class="avatar" :src="avatarUrl(p.avatar)" alt="avatar" />
        <div v-else class="avatar">🐱</div>
        <div class="info"><h3>{{ p.name }}</h3><p>{{ p.breed_name || '品种未知' }} · {{ p.color_name || '毛色未知' }} · {{ p.age || 0 }}岁 · {{ genderLabel(p.gender) }}</p></div>
        <button class="bind-btn" @click="bind(p)">绑定</button>
      </div>
    </template>

    <router-link to="/test" class="act" style="margin-top: 16px; display: flex; text-decoration: none;">
      <span style="font-size: 36px;">🧠</span>
      <div style="text-decoration: none;"><h3 style="font-size: 15px; color: #333; margin-bottom: 2px;">猫咪性格测试</h3><p style="font-size: 12px; color: #999;">8道题测出猫咪真实性格</p></div>
    </router-link>

    <!-- 弹窗 -->
    <div v-if="showForm" class="modal" @click="showForm = false">
      <div class="mbody" @click.stop>
        <div class="mheader">
          <h3>添加新猫咪 🐱</h3>
          <span class="mclose" @click="showForm = false">✕</span>
        </div>

        <div class="avatar-upload" @click="triggerAvatar">
          <img v-if="avatarPreview" class="avatar-preview" :src="avatarPreview" alt="preview" />
          <div v-else class="avatar-placeholder">
            <span class="camera-icon">📷</span>
            <span class="upload-text">点击上传猫咪头像</span>
          </div>
          <input ref="avatarInput" type="file" accept="image/*" hidden @change="onAvatarChange" />
        </div>

        <div class="row">
          <div class="field">
            <label>猫咪名字 *</label>
            <input v-model="form.name" placeholder="如：咪咪" />
          </div>
          <div class="field">
            <label>品种</label>
            <select v-model="form.breed_id">
              <option :value="null" disabled>选择品种</option>
              <option v-for="b in breeds" :key="b.id" :value="b.id">{{ b.name }}</option>
            </select>
          </div>
        </div>

        <div class="row">
          <div class="field">
            <label>性别</label>
            <select v-model="form.gender">
              <option value="unknown">未知</option>
              <option value="male">公</option>
              <option value="female">母</option>
            </select>
          </div>
          <div class="field">
            <label>生日</label>
            <input v-model="form.birthday" type="date" placeholder="年/月/日" />
          </div>
        </div>

        <div class="row">
          <div class="field">
            <label>体重 (kg)</label>
            <input v-model="form.weight" type="number" step="0.1" placeholder="4.5" />
          </div>
          <div class="field">
            <label>饮食偏好</label>
            <input v-model="form.dietary_preference" placeholder="如：爱吃鸡肉罐头" />
          </div>
        </div>

        <div class="field">
          <label>备注</label>
          <textarea v-model="form.notes" placeholder="特殊情况或习惯..."></textarea>
        </div>

        <div class="btns"><button @click="showForm = false">取消</button><button class="ok" @click="save">添加猫咪</button></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import { useAuth } from '../stores/auth'

const { state, isLoggedIn, logout: authLogout } = useAuth()
const router = useRouter()
const profiles = ref([])
const breeds = ref([])
const colors = ref([])
const showForm = ref(false)
const avatarFile = ref(null)
const avatarPreview = ref('')
const avatarInput = ref(null)
const form = ref({
  name: '', breed_id: null, color_id: null,
  gender: 'unknown', birthday: '', age: '', weight: '',
  dietary_preference: '', notes: ''
})

const myProfiles = computed(() => profiles.value.filter(p => p.user === state.user?.id))
const bindableProfiles = computed(() => profiles.value.filter(p => !p.user))

const genderLabel = (g) => ({ male: '公', female: '母' }[g] || '未知')
const avatarUrl = (path) => path

const fetch = async () => {
  try { profiles.value = (await api.get('/cat-profiles/')).data } catch (e) {}
}

const fetchDicts = async () => {
  try { breeds.value = (await api.get('/cat-breeds/')).data } catch (e) {}
  try { colors.value = (await api.get('/cat-colors/')).data } catch (e) {}
}

const resetForm = () => {
  form.value = { name: '', breed_id: null, color_id: null, gender: 'unknown', birthday: '', age: '', weight: '', dietary_preference: '', notes: '' }
  avatarFile.value = null
  avatarPreview.value = ''
}

const openForm = () => {
  if (!isLoggedIn.value) { router.push('/login'); return }
  if (!breeds.value.length) fetchDicts()
  resetForm()
  showForm.value = true
}

const triggerAvatar = () => {
  avatarInput.value?.click()
}

const onAvatarChange = (e) => {
  const file = e.target.files[0]
  if (!file) return
  avatarFile.value = file
  const reader = new FileReader()
  reader.onload = (ev) => { avatarPreview.value = ev.target.result }
  reader.readAsDataURL(file)
}

const uploadAvatar = async (profileId) => {
  if (!avatarFile.value) return
  const fd = new FormData()
  fd.append('avatar', avatarFile.value)
  await api.post(`/cat-profiles/${profileId}/upload_avatar/`, fd)
}

const save = async () => {
  if (!form.value.name) return alert('请输入猫咪名字')
  try {
    const payload = {
      name: form.value.name,
      breed_id: form.value.breed_id || null,
      color_id: form.value.color_id || null,
      gender: form.value.gender,
      birthday: form.value.birthday || null,
      age: parseFloat(form.value.age) || null,
      weight: parseFloat(form.value.weight) || null,
      dietary_preference: form.value.dietary_preference,
      notes: form.value.notes,
    }
    const res = await api.post('/cat-profiles/', payload)
    if (res.data?.id) await uploadAvatar(res.data.id)
    showForm.value = false
    resetForm()
    fetch()
  } catch (e) {
    alert('创建失败，请先登录')
  }
}

const bind = async (profile) => {
  try { await api.post(`/cat-profiles/${profile.id}/bind/`); fetch() } catch (e) { alert('绑定失败') }
}

const unbind = async (profile) => {
  try { await api.post(`/cat-profiles/${profile.id}/unbind/`); fetch() } catch (e) { alert('解除绑定失败') }
}

const logout = () => { authLogout(); fetch() }

const goLogin = () => router.push('/login')

onMounted(() => { fetch(); fetchDicts() })
</script>

<style scoped>
.page { padding: 16px; }
.hd { display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; }
h2 { font-size: 22px; }
.sub { color: #999; font-size: 13px; margin-bottom: 16px; }

.user-badge { font-size: 13px; color: #FF9800; cursor: pointer; font-weight: 500; }
.login-link { font-size: 13px; color: #FF9800; font-weight: 500; text-decoration: none; }

.section-title { font-size: 14px; color: #999; margin: 8px 0 10px; }

.empty { text-align: center; padding: 40px 0; }
.empty span { font-size: 44px; display: block; margin-bottom: 10px; }
.empty p { color: #999; font-size: 13px; }

.card { background: #fff; border-radius: 14px; padding: 14px; display: flex; align-items: center; gap: 14px; margin-bottom: 10px; box-shadow: 0 2px 6px rgba(0,0,0,0.05); }
.owned { border-left: 4px solid #FF9800; }
.avatar { width: 50px; height: 50px; border-radius: 50%; background: linear-gradient(135deg, #4DB6AC, #009688); display: flex; align-items: center; justify-content: center; font-size: 26px; flex-shrink: 0; object-fit: cover; }
.info { flex: 1; }
.card h3 { font-size: 16px; margin-bottom: 2px; }
.card p { font-size: 12px; color: #999; }
.tag-mine { font-size: 11px; background: #FFF3E0; color: #FF9800; padding: 1px 8px; border-radius: 8px; margin-left: 6px; }

.bind-btn, .unbind-btn { padding: 6px 14px; border-radius: 8px; font-size: 12px; border: none; cursor: pointer; flex-shrink: 0; }
.bind-btn { background: #FF9800; color: #fff; }
.unbind-btn { background: #f5f5f5; color: #999; }

.add { width: 100%; padding: 12px; border: 2px dashed #e0e0e0; border-radius: 10px; background: transparent; font-size: 14px; color: #999; cursor: pointer; margin-bottom: 16px; }

.act { background: #fff; border-radius: 14px; padding: 16px; display: flex; align-items: center; gap: 14px; box-shadow: 0 2px 6px rgba(0,0,0,0.05); }

.modal { position: fixed; inset: 0; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center; z-index: 1000; }
.mbody { background: #fff; border-radius: 16px; padding: 20px; width: 90%; max-width: 360px; max-height: 85vh; overflow-y: auto; }
.mheader { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.mheader h3 { margin: 0; font-size: 18px; }
.mclose { font-size: 20px; color: #999; cursor: pointer; }

.avatar-upload {
  width: 100px; height: 100px; border: 2px dashed #FFD54F;
  border-radius: 12px; margin: 0 auto 16px;
  display: flex; align-items: center; justify-content: center;
  overflow: hidden; background: #FFFDF5; cursor: pointer;
}
.avatar-placeholder { display: flex; flex-direction: column; align-items: center; }
.camera-icon { font-size: 28px; margin-bottom: 4px; }
.upload-text { font-size: 12px; color: #999; }
.avatar-preview { width: 100%; height: 100%; object-fit: cover; }

.row { display: flex; gap: 10px; margin-bottom: 10px; }
.field { flex: 1; display: flex; flex-direction: column; }
.field label { font-size: 13px; color: #666; margin-bottom: 4px; }
.mbody input, .mbody select, .mbody textarea {
  width: 100%; padding: 10px; border: 1px solid #e0e0e0;
  border-radius: 10px; font-size: 14px; box-sizing: border-box; background: #fff;
}
.mbody textarea { height: 70px; resize: none; }
.btns { display: flex; gap: 10px; margin-top: 12px; }
.btns button { flex: 1; padding: 10px; border-radius: 10px; cursor: pointer; border: 1px solid #e0e0e0; background: #fff; }
.btns .ok { background: linear-gradient(160deg, #FFD54F, #FF9800); color: #fff; border: none; }
</style>

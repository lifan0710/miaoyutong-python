<template>
  <div class="page">
    <div class="hd">
      <h2>猫友社区 👥</h2>
      <button class="add" @click="openModal">+</button>
    </div>
    <div class="banner">
      <div><span class="tag">社区活动</span><h3>#最萌睡姿</h3><p>晒出猫咪最萌的睡相</p></div>
      <span class="emb">😴</span>
    </div>
    <div v-for="p in posts" :key="p.id" class="post">
      <div class="meta"><span>{{ p.author }}</span><span>{{ fmt(p.created_at) }}</span></div>
      <h3>{{ p.title }}</h3>
      <p>{{ p.content }}</p>
      <button class="like" @click="handleLike(p)">❤️ {{ p.likes_count }}</button>
    </div>
    <div v-if="show" class="modal" @click="show = false">
      <div class="mbody" @click.stop>
        <h3>发布新帖</h3>
        <input v-model="form.title" placeholder="标题" />
        <textarea v-model="form.content" placeholder="写下你的分享..." rows="3"></textarea>
        <div class="btns"><button @click="show = false">取消</button><button class="ok" @click="submit">发布</button></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import { useAuth } from '../stores/auth'

const { isLoggedIn } = useAuth()
const router = useRouter()
const posts = ref([])
const show = ref(false)
const form = ref({ title: '', content: '' })

const fmt = (t) => t ? new Date(t).toLocaleDateString('zh-CN') : ''

const fetchPosts = async () => { try { posts.value = (await api.get('/community-posts/')).data } catch (e) { } }
const handleLike = async (p) => { try { await api.post(`/community-posts/${p.id}/like/`); p.likes_count++ } catch (e) { } }

const openModal = () => {
  if (!isLoggedIn) { router.push('/login'); return }
  show.value = true
}

const submit = async () => {
  if (!form.value.title || !form.value.content) return alert('请填写完整')
  try { await api.post('/community-posts/', form.value); show.value = false; form.value = { title: '', content: '' }; fetchPosts() } catch (e) { alert('发布失败，请登录后再试') }
}

onMounted(fetchPosts)
</script>

<style scoped>
.page { padding: 16px; }
.hd { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.hd h2 { font-size: 22px; }
.add { width: 34px; height: 34px; border-radius: 10px; background: linear-gradient(135deg, #FFD54F, #FF9800); border: none; color: #fff; font-size: 20px; cursor: pointer; }
.banner { background: linear-gradient(135deg, #F48FB1, #E91E63); border-radius: 16px; padding: 16px; color: #fff; display: flex; justify-content: space-between; margin-bottom: 14px; }
.tag { font-size: 11px; opacity: 0.8; }
.banner h3 { font-size: 18px; margin: 2px 0; }
.banner p { font-size: 11px; opacity: 0.9; }
.emb { font-size: 40px; }
.post { background: #fff; border-radius: 14px; padding: 14px; margin-bottom: 10px; box-shadow: 0 2px 6px rgba(0,0,0,0.05); }
.meta { display: flex; justify-content: space-between; font-size: 11px; color: #999; margin-bottom: 6px; }
.post h3 { font-size: 15px; margin-bottom: 6px; }
.post p { font-size: 13px; color: #666; line-height: 1.5; margin-bottom: 10px; }
.like { background: none; border: none; color: #999; font-size: 13px; cursor: pointer; padding: 0; }
.modal { position: fixed; inset: 0; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center; z-index: 1000; }
.mbody { background: #fff; border-radius: 16px; padding: 20px; width: 90%; max-width: 360px; }
.mbody h3 { margin-bottom: 14px; }
.mbody input, .mbody textarea { width: 100%; padding: 10px; border: 1px solid #e0e0e0; border-radius: 10px; margin-bottom: 10px; font-size: 14px; }
.btns { display: flex; gap: 10px; justify-content: flex-end; }
.btns button { padding: 8px 18px; border-radius: 10px; border: 1px solid #e0e0e0; background: #fff; cursor: pointer; }
.btns .ok { background: #FF9800; color: #fff; border: none; }
</style>

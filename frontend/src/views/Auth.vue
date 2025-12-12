<template>
  <div class="auth-container">
    <div class="auth-card">
      <h2>{{ isLogin ? '登录' : '注册' }}</h2>
      <form @submit.prevent="handleSubmit">
        <div class="form-group">
          <label for="username">用户名</label>
          <input
            type="text"
            id="username"
            v-model="authStore.form.username"
            required
            placeholder="请输入用户名"
          />
        </div>
        <div class="form-group">
          <label for="password">密码</label>
          <input
            type="password"
            id="password"
            v-model="password"
            required
            placeholder="请输入密码"
          />
        </div>
        <button type="submit" class="btn-primary">{{ isLogin ? '登录' : '注册' }}</button>
        <p class="toggle-text">
          {{ isLogin ? '还没有账号？' : '已有账号？' }}
          <span @click="toggleMode">{{ isLogin ? '去注册' : '去登录' }}</span>
        </p>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/authStore'
import sha256 from 'crypto-js/sha256'
import encHex from 'crypto-js/enc-hex'

const router = useRouter()
const isLogin = ref(true)
const authStore = useAuthStore()
const password = ref('')

const toggleMode = () => {
  isLogin.value = !isLogin.value
}

const handleSubmit = async () => {
  try {
    // 使用SHA-256对密码进行哈希处理
    const hashedPassword = sha256(password.value).toString(encHex)
    
    const url = isLogin.value ? '/api/auth/login' : '/api/auth/register'
    const response = await axios.post(url, {
      username: authStore.form.username,
      password: hashedPassword
    })
    localStorage.setItem('token', response.data.access_token)
    // 登录成功后清空本地密码
    password.value = ''
    router.push('/tools')
  } catch (error) {
    alert(error.response?.data?.detail || '操作失败')
  }
}
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 20px;
}

.auth-card {
  background: white;
  padding: 40px;
  border-radius: 12px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

.auth-card h2 {
  text-align: center;
  margin-bottom: 30px;
  color: #333;
  font-size: 24px;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  color: #666;
  font-weight: 500;
}

.form-group input {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 16px;
  transition: border-color 0.3s ease;
}

.form-group input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
}

.btn-primary {
  width: 100%;
  padding: 12px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.toggle-text {
  text-align: center;
  margin-top: 20px;
  color: #666;
  font-size: 14px;
}

.toggle-text span {
  color: #667eea;
  cursor: pointer;
  font-weight: 600;
  margin-left: 5px;
}

.toggle-text span:hover {
  text-decoration: underline;
}
</style>
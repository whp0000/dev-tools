<template>
  <div class="auth-container">
    <div class="auth-card">
      <h1>开发者工具</h1>
      <h2>{{ getTitle() }}</h2>
      
      <!-- 注册表单 -->
      <form v-if="!isLogin && !isEmailVerification && !isForgotPassword && !isResetPassword" @submit.prevent="handleRegister">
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
          <label for="email">邮箱</label>
          <input
            type="email"
            id="email"
            v-model="authStore.form.email"
            required
            placeholder="请输入邮箱"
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
        <div class="form-group">
          <label for="confirmPassword">确认密码</label>
          <input
            type="password"
            id="confirmPassword"
            v-model="confirmPassword"
            required
            placeholder="请确认密码"
          />
        </div>
        <div class="form-group verification-code-group">
          <div>
            <label for="verificationCode">验证码</label>
            <input
              type="text"
              id="verificationCode"
              v-model="authStore.form.verificationCode"
              required
              placeholder="请输入验证码"
            />
          </div>
          <button type="button" class="btn-send-code" :disabled="isSendingCode" @click="sendRegisterCode">
            {{ isSendingCode ? `${countdown}s后重新发送` : '发送验证码' }}
          </button>
        </div>
        <button type="submit" class="btn-primary">注册</button>
        <p class="toggle-text">
          已有账号？
          <span @click="toggleMode">去登录</span>
        </p>
      </form>
      
      <!-- 登录表单 -->
      <form v-else-if="isLogin && !isEmailVerification && !isForgotPassword && !isResetPassword" @submit.prevent="handleLogin">
        <div class="form-group">
          <label for="login-type">登录方式</label>
          <div class="login-type-switch">
            <button type="button" class="login-type-btn" :class="{ active: loginType === 'password' }" @click="loginType = 'password'">密码登录</button>
            <button type="button" class="login-type-btn" :class="{ active: loginType === 'emailCode' }" @click="loginType = 'emailCode'">邮箱验证码登录</button>
          </div>
        </div>
        
        <!-- 密码登录 -->
        <div v-if="loginType === 'password'">
          <div class="form-group">
            <label for="username">用户名/邮箱</label>
            <input
              type="text"
              id="username"
              v-model="authStore.form.username"
              required
              placeholder="请输入用户名或邮箱"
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
        </div>
        
        <!-- 邮箱验证码登录 -->
        <div v-else>
          <div class="form-group">
            <label for="email">邮箱</label>
            <input
              type="email"
              id="email"
              v-model="authStore.form.email"
              required
              placeholder="请输入邮箱"
            />
          </div>
          <div class="form-group verification-code-group">
            <div>
              <label for="verificationCode">验证码</label>
              <input
                type="text"
                id="verificationCode"
                v-model="authStore.form.verificationCode"
                required
                placeholder="请输入验证码"
              />
            </div>
            <button type="button" class="btn-send-code" :disabled="isSendingCode" @click="sendVerificationCode">
              {{ isSendingCode ? `${countdown}s后重新发送` : '发送验证码' }}
            </button>
          </div>
        </div>
        
        <button type="submit" class="btn-primary">登录</button>
        <p class="toggle-text">
          还没有账号？
          <span @click="toggleMode">去注册</span>
        </p>
        <p class="toggle-text">
          <span @click="isForgotPassword = true">忘记密码？</span>
        </p>
      </form>
      
      <!-- 邮箱验证表单 -->
      <form v-if="isEmailVerification" @submit.prevent="handleEmailVerification">
        <div class="form-group">
          <label for="email">邮箱</label>
          <input
            type="email"
            id="email"
            v-model="authStore.form.email"
            required
            placeholder="请输入邮箱"
          />
        </div>
        <div class="form-group verification-code-group">
          <div>
            <label for="verificationCode">验证码</label>
            <input
              type="text"
              id="verificationCode"
              v-model="authStore.form.verificationCode"
              required
              placeholder="请输入验证码"
            />
          </div>
          <button type="button" class="btn-send-code" :disabled="isSendingCode" @click="sendVerificationCode">
            {{ isSendingCode ? `${countdown}s后重新发送` : '发送验证码' }}
          </button>
        </div>
        <button type="submit" class="btn-primary">验证邮箱</button>
        <p class="toggle-text">
          <span @click="resetAuthFlow">返回登录</span>
        </p>
      </form>
      
      <!-- 忘记密码表单 -->
      <form v-if="isForgotPassword" @submit.prevent="handleForgotPassword">
        <div class="form-group">
          <label for="email">邮箱</label>
          <input
            type="email"
            id="email"
            v-model="authStore.form.email"
            required
            placeholder="请输入注册邮箱"
          />
        </div>
        <div class="form-group verification-code-group">
          <div>
            <label for="verificationCode">验证码</label>
            <input
              type="text"
              id="verificationCode"
              v-model="authStore.form.verificationCode"
              required
              placeholder="请输入验证码"
            />
          </div>
          <button type="button" class="btn-send-code" :disabled="isSendingCode" @click="sendResetPasswordCode">
            {{ isSendingCode ? `${countdown}s后重新发送` : '发送验证码' }}
          </button>
        </div>
        <button type="submit" class="btn-primary">验证验证码</button>
        <p class="toggle-text">
          <span @click="resetAuthFlow">返回登录</span>
        </p>
      </form>
      
      <!-- 重置密码表单 -->
      <form v-if="isResetPassword" @submit.prevent="handleResetPassword">
        <div class="form-group">
          <label for="email">邮箱</label>
          <input
            type="email"
            id="email"
            v-model="authStore.form.email"
            required
            placeholder="请输入邮箱"
          />
        </div>
        <div class="form-group verification-code-group">
          <div>
            <label for="verificationCode">验证码</label>
            <input
              type="text"
              id="verificationCode"
              v-model="authStore.form.verificationCode"
              required
              placeholder="请输入验证码"
            />
          </div>
          <button type="button" class="btn-send-code" :disabled="isSendingCode" @click="sendResetPasswordCode">
            {{ isSendingCode ? `${countdown}s后重新发送` : '发送验证码' }}
          </button>
        </div>
        <div class="form-group">
          <label for="newPassword">新密码</label>
          <input
            type="password"
            id="newPassword"
            v-model="authStore.form.newPassword"
            required
            placeholder="请输入新密码"
          />
        </div>
        <div class="form-group">
          <label for="confirmNewPassword">确认新密码</label>
          <input
            type="password"
            id="confirmNewPassword"
            v-model="confirmPassword"
            required
            placeholder="请确认新密码"
          />
        </div>
        <button type="submit" class="btn-primary">重置密码</button>
        <p class="toggle-text">
          <span @click="resetAuthFlow">返回登录</span>
        </p>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/authStore'
import sha256 from 'crypto-js/sha256'
import encHex from 'crypto-js/enc-hex'

const router = useRouter()
const isLogin = ref(true)
const isEmailVerification = ref(false)
const isForgotPassword = ref(false)
const isResetPassword = ref(false)
const loginType = ref('password')
const authStore = useAuthStore()
const password = ref('')
const confirmPassword = ref('')
const isSendingCode = ref(false)
const countdown = ref(60)
let countdownTimer = null

const toggleMode = () => {
  isLogin.value = !isLogin.value
  authStore.resetForm()
  password.value = ''
  confirmPassword.value = ''
}

const resetAuthFlow = () => {
  isLogin.value = true
  isEmailVerification.value = false
  isForgotPassword.value = false
  isResetPassword.value = false
  loginType.value = 'password'
  authStore.resetForm()
  password.value = ''
  confirmPassword.value = ''
}

const getTitle = () => {
  if (isEmailVerification.value) return '邮箱验证'
  if (isForgotPassword.value) return '忘记密码'
  if (isResetPassword.value) return '重置密码'
  return isLogin.value ? '登录' : '注册'
}

// 发送注册验证码
const sendRegisterCode = async () => {
  try {
    if (isSendingCode.value) return
    
    // 简单验证表单
    if (!authStore.form.username || !authStore.form.email || !password.value || !confirmPassword.value) {
      alert('请先填写用户名、邮箱、密码和确认密码')
      return
    }
    
    // 验证密码一致性
    if (password.value !== confirmPassword.value) {
      alert('两次输入的密码不一致')
      return
    }
    
    isSendingCode.value = true
    countdown.value = 60
    
    // 使用SHA-256对密码进行哈希处理
    const hashedPassword = sha256(password.value).toString(encHex)
    
    // 发送验证码请求
    await axios.post('/api/auth/register/send-code', {
      username: authStore.form.username,
      email: authStore.form.email,
      password: hashedPassword,
      confirm_password: hashedPassword
    })
    
    alert('验证码发送成功，请注意查收')
    
    // 开始倒计时
    countdownTimer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) {
        isSendingCode.value = false
        clearInterval(countdownTimer)
      }
    }, 1000)
  } catch (error) {
    alert(error.response?.data?.detail || '发送验证码失败')
    isSendingCode.value = false
  }
}

// 发送验证码
const sendVerificationCode = async () => {
  try {
    if (isSendingCode.value) return
    
    isSendingCode.value = true
    countdown.value = 60
    
    // 发送验证码请求
    await axios.post('/api/auth/send-verification-code', {
      email: authStore.form.email
    })
    
    alert('验证码发送成功，请注意查收')
    
    // 开始倒计时
    countdownTimer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) {
        isSendingCode.value = false
        clearInterval(countdownTimer)
      }
    }, 1000)
  } catch (error) {
    alert(error.response?.data?.detail || '发送验证码失败')
    isSendingCode.value = false
  }
}

// 发送重置密码验证码
const sendResetPasswordCode = async () => {
  try {
    if (isSendingCode.value) return
    
    isSendingCode.value = true
    countdown.value = 60
    
    // 发送重置密码验证码请求
    await axios.post('/api/auth/forgot-password', {
      email: authStore.form.email
    })
    
    alert('重置密码验证码发送成功，请注意查收')
    
    // 开始倒计时
    countdownTimer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) {
        isSendingCode.value = false
        clearInterval(countdownTimer)
      }
    }, 1000)
  } catch (error) {
    alert(error.response?.data?.detail || '发送验证码失败')
    isSendingCode.value = false
  }
}

// 处理注册
const handleRegister = async () => {
  try {
    if (!authStore.form.verificationCode) {
      alert('请输入验证码')
      return
    }
    
    // 调用注册验证API
    const response = await axios.post('/api/auth/register/verify', {
      email: authStore.form.email,
      code: authStore.form.verificationCode
    })
    
    localStorage.setItem('token', response.data.access_token)
    // 注册成功后清空表单
    authStore.resetForm()
    password.value = ''
    confirmPassword.value = ''
    router.push('/tools')
  } catch (error) {
    alert(error.response?.data?.detail || '注册失败')
  }
}

// 处理登录
const handleLogin = async () => {
  try {
    let response
    
    if (loginType.value === 'password') {
      // 使用SHA-256对密码进行哈希处理
      const hashedPassword = sha256(password.value).toString(encHex)
      
      response = await axios.post('/api/auth/login', {
        username: authStore.form.username,
        password: hashedPassword
      })
    } else {
      // 邮箱验证码登录
      response = await axios.post('/api/auth/login/email', {
        email: authStore.form.email,
        code: authStore.form.verificationCode
      })
    }
    
    localStorage.setItem('token', response.data.access_token)
    // 登录成功后重置表单
    authStore.resetForm()
    password.value = ''
    // 导航到工具页面
    router.push('/tools')
  } catch (error) {
    alert(error.response?.data?.detail || '登录失败')
  }
}

// 处理邮箱验证
const handleEmailVerification = async () => {
  try {
    const response = await axios.post('/api/auth/verify-email', {
      email: authStore.form.email,
      code: authStore.form.verificationCode
    })
    
    localStorage.setItem('token', response.data.access_token)
    // 验证成功后清空表单
    authStore.resetForm()
    password.value = ''
    router.push('/tools')
  } catch (error) {
    alert(error.response?.data?.detail || '验证失败')
  }
}

// 处理忘记密码
const handleForgotPassword = async () => {
  try {
    // 调用验证码验证API
    const response = await axios.post('/api/auth/forgot-password/verify', {
      email: authStore.form.email,
      code: authStore.form.verificationCode
    })
    
    alert('验证码验证成功，请设置新密码')
    isForgotPassword.value = false
    isResetPassword.value = true
  } catch (error) {
    alert(error.response?.data?.detail || '验证码验证失败')
  }
}

// 处理重置密码
const handleResetPassword = async () => {
  try {
    // 验证密码一致性
    if (authStore.form.newPassword !== confirmPassword.value) {
      alert('两次输入的新密码不一致')
      return
    }
    
    // 使用SHA-256对新密码进行哈希处理
    const hashedPassword = sha256(authStore.form.newPassword).toString(encHex)
    
    await axios.post('/api/auth/reset-password', {
      email: authStore.form.email,
      code: authStore.form.verificationCode,
      new_password: hashedPassword,
      confirm_password: hashedPassword
    })
    
    alert('密码重置成功，请登录')
    resetAuthFlow()
  } catch (error) {
    alert(error.response?.data?.detail || '重置密码失败')
  }
}
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
  flex: 1;
}

.auth-card {
  background: white;
  padding: 40px;
  border-radius: 12px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

.auth-card h1 {
  text-align: center;
  margin-bottom: 20px;
  color: #667eea;
  font-size: 50px;
  font-weight: 700;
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

/* 登录方式切换 */
.login-type-switch {
  display: flex;
  gap: 10px;
  margin-top: 10px;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.login-type-btn {
  flex: 1;
  padding: 12px 16px;
  border: none;
  background: #f8f9fa;
  border-radius: 0;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  font-weight: 500;
  color: #6c757d;
}

.login-type-btn:hover {
  background: #e9ecef;
  color: #495057;
}

.login-type-btn.active {
  background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
  color: white;
  font-weight: 600;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3);
}

/* 验证码发送按钮 */
.verification-code-group {
  display: flex;
  gap: 10px;
  align-items: flex-end;
}

.verification-code-group > div {
  flex: 1;
}

.btn-send-code {
  padding: 12px 16px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  font-size: 14px;
}

.btn-send-code:hover:not(:disabled) {
  background: #5a6fd8;
}

.btn-send-code:disabled {
  background: #ccc;
  cursor: not-allowed;
}
</style>
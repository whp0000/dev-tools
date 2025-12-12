import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    form: {
      username: '',
      email: '',
      verificationCode: '',
      newPassword: ''
    },
    currentUser: null // 存储当前登录用户信息
  }),
  actions: {
    updateForm(field, value) {
      this.form[field] = value
    },
    resetForm() {
      this.form = {
        username: '',
        email: '',
        verificationCode: '',
        newPassword: ''
      }
    },
    async fetchCurrentUser() {
      try {
        const token = localStorage.getItem('token')
        if (!token) return
        
        const response = await fetch('/api/auth/me', {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (response.ok) {
          const user = await response.json()
          this.currentUser = user
        }
      } catch (error) {
        console.error('Failed to fetch current user:', error)
      }
    },
    setCurrentUser(user) {
      this.currentUser = user
    }
  }
})
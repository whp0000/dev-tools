import { defineStore } from 'pinia'

export const useVersionStore = defineStore('version', {
  state: () => ({
    frontendVersion: '1.0.3', // 前端版本号，直接写在代码中
    backendVersion: null, // 后端版本号，从API获取
    isBackendVersionLoaded: false // 标记是否已获取后端版本号
  }),
  actions: {
    async fetchBackendVersion() {
      // 只获取一次后端版本号
      if (this.isBackendVersionLoaded) {
        return
      }
      
      try {
        const response = await fetch('/api/')
        if (response.ok) {
          const data = await response.json()
          this.backendVersion = data.version || 'Unknown'
          this.isBackendVersionLoaded = true
        }
      } catch (error) {
        console.error('Failed to fetch backend version:', error)
        this.backendVersion = 'Unknown'
        this.isBackendVersionLoaded = true
      }
    }
  }
})
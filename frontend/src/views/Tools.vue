<template>
  <div class="tools-container">
    <div class="header">
      <h1>开发者工具</h1>
      <div class="user-info" @contextmenu.prevent="showContextMenu($event)">
          <el-avatar :size="32">
            <span class="el-icon-user"></span>
          </el-avatar>
          <span class="username">{{ authStore.currentUser ? authStore.currentUser.username : '未知用户' }}</span>
        </div>
    </div>
    <!-- 右键菜单 -->
    <div ref="contextmenu" class="context-menu" v-show="menuVisible" :style="menuStyle">
      <div class="menu-item" @click="goToAdmin" v-if="isAdmin">后台管理</div>
      <div class="menu-item" @click="logout">退出登录</div>
    </div>
    <div class="tools-grid">
      <div
        v-for="tool in tools"
        :key="tool.id"
        class="tool-card"
        @click="navigateToTool(tool)"
      >
        <div class="tool-info">
          <h3>{{ tool.name }}</h3>
          <p class="tool-author" v-if="tool.author">作者: {{ tool.author }}</p>
          <p class="tool-status" v-else>{{ tool.status }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/authStore'

const router = useRouter()
const tools = ref([])
const contextmenu = ref(null)
const authStore = useAuthStore()
const menuVisible = ref(false)
const menuStyle = ref({})
const isAdmin = ref(false) // 管理员标识

onMounted(async () => {
  try {
    const response = await axios.get('/api/tools')
    tools.value = response.data
  } catch (error) {
    console.error('Failed to fetch tools:', error)
    // 使用默认数据
    tools.value = [
      { id: 1, name: '工作记录', author: '王海平', status: 'active' },
      { id: 2, name: '待开发', author: '', status: 'pending' },
      { id: 3, name: '待开发', author: '', status: 'pending' },
      { id: 4, name: '待开发', author: '', status: 'pending' }
    ]
  }
  
  // 获取当前用户信息
  try {
    await authStore.fetchCurrentUser()
    isAdmin.value = authStore.currentUser?.is_admin || false
  } catch (error) {
    console.error('Failed to fetch user info:', error)
  }
})

const navigateToTool = (tool) => {
  if (tool.name === '工作记录') {
    router.push('/tool/work-record')
  } else {
    router.push('/tool/coming-soon')
  }
}

// 显示右键菜单
const showContextMenu = (event) => {
  menuStyle.value = {
    top: `${event.clientY}px`,
    left: `${event.clientX}px`
  }
  menuVisible.value = true
  
  // 点击其他地方关闭菜单
  document.addEventListener('click', hideContextMenu)
}

// 隐藏右键菜单
const hideContextMenu = () => {
  menuVisible.value = false
  document.removeEventListener('click', hideContextMenu)
}

// 跳转到后台管理
const goToAdmin = () => {
  router.push('/admin')
  // 关闭菜单
  hideContextMenu()
}

// 退出登录
const logout = () => {
  // 清除本地存储的token
  localStorage.removeItem('token')
  // 重置表单和当前用户信息
  authStore.resetForm()
  authStore.currentUser = null
  // 跳转到登录页或首页
  router.push('/')
  // 关闭菜单
  hideContextMenu()
}
</script>

<style scoped>
.tools-container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 20px;
  flex: 1;
  overflow-y: auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40px;
  flex-wrap: wrap;
  gap: 20px;
}

.user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
  padding: 8px;
  border-radius: 8px;
  transition: background-color 0.3s;
}

.user-info:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.username {
  margin-left: 8px;
  color: white;
  font-weight: 500;
}

/* 自定义右键菜单样式 */
.context-menu {
  position: fixed;
  z-index: 1000;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  padding: 4px 0;
}

.menu-item {
  padding: 8px 16px;
  cursor: pointer;
  font-size: 14px;
  color: #333;
  transition: background-color 0.3s;
}

.menu-item:hover {
  background-color: #f5f7fa;
}

.tools-container h1 {
  color: white;
  font-size: 36px;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
  margin: 0;
}

.tools-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  min-height: 0;
}

.tool-card {
  background: white;
  border-radius: 16px;
  padding: 25px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.tool-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
  border-color: #667eea;
}

.tool-info h3 {
  font-size: 22px;
  color: #333;
  margin-bottom: 10px;
}

.tool-author {
  color: #667eea;
  font-weight: 600;
  margin: 0;
  font-size: 14px;
}

.tool-status {
  color: #999;
  font-style: italic;
  margin: 0;
  font-size: 14px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .tools-container {
    padding: 20px 15px;
  }
  
  .tools-container h1 {
    font-size: 28px;
  }
  
  .header {
    margin-bottom: 30px;
  }
  
  .tools-grid {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .tool-card {
    padding: 20px;
  }
  
  .tool-info h3 {
    font-size: 20px;
  }
}

@media (max-width: 480px) {
  .tools-container {
    padding: 15px 10px;
  }
  
  .tools-container h1 {
    font-size: 24px;
  }
  
  .header {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  
  .user-info {
    align-self: flex-end;
  }
  
  .tool-card {
    padding: 18px;
  }
  
  .tool-info h3 {
    font-size: 18px;
  }
}
</style>
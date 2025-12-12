<template>
  <div class="admin-container">
    <h1>后台管理</h1>
    
    <div class="admin-menu">
      <button @click="activeTab = 'users'" :class="{ active: activeTab === 'users' }">用户管理</button>
      <button @click="activeTab = 'login-records'" :class="{ active: activeTab === 'login-records' }">登录记录</button>
      <button @click="activeTab = 'register-records'" :class="{ active: activeTab === 'register-records' }">注册记录</button>
      <button @click="activeTab = 'tool-usage'" :class="{ active: activeTab === 'tool-usage' }">工具使用记录</button>
    </div>

    <div class="admin-content">
      <!-- 用户管理 -->
      <div v-if="activeTab === 'users'" class="tab-content">
        <h2>所有用户</h2>
        <table class="admin-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>用户名</th>
              <th>是否管理员</th>
              <th>创建时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="user in users" :key="user.id">
              <td>{{ user.id }}</td>
              <td>{{ user.username }}</td>
              <td>{{ user.is_admin ? '是' : '否' }}</td>
              <td>{{ formatDate(user.created_at) }}</td>
              <td>
                <button @click="viewUserDetails(user)">查看详情</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 登录记录 -->
      <div v-if="activeTab === 'login-records'" class="tab-content">
        <h2>登录记录</h2>
        <div class="filter-section">
          <input type="text" v-model="usernameFilter" placeholder="按用户名过滤">
          <button @click="fetchLoginRecords">搜索</button>
        </div>
        <table class="admin-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>用户名</th>
              <th>登录时间</th>
              <th>IP地址</th>
              <th>登录状态</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="record in loginRecords" :key="record.id">
              <td>{{ record.id }}</td>
              <td>{{ record.user_id }}</td>
              <td>{{ formatDate(record.login_time) }}</td>
              <td>{{ record.ip_address }}</td>
              <td>
                <span :class="record.login_status === 'success' ? 'status-success' : 'status-failed'">
                  {{ record.login_status === 'success' ? '成功' : '失败' }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 注册记录 -->
      <div v-if="activeTab === 'register-records'" class="tab-content">
        <h2>注册记录</h2>
        <div class="filter-section">
          <input type="text" v-model="usernameFilter" placeholder="按用户名过滤">
          <input type="text" v-model="emailFilter" placeholder="按邮箱过滤">
          <button @click="fetchRegisterRecords">搜索</button>
        </div>
        <table class="admin-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>用户名</th>
              <th>邮箱</th>
              <th>注册时间</th>
              <th>IP地址</th>
              <th>注册状态</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="record in registerRecords" :key="record.id">
              <td>{{ record.id }}</td>
              <td>{{ record.username }}</td>
              <td>{{ record.email }}</td>
              <td>{{ formatDate(record.register_time) }}</td>
              <td>{{ record.ip_address }}</td>
              <td>
                <span :class="record.register_status === 'success' ? 'status-success' : 'status-failed'">
                  {{ record.register_status === 'success' ? '成功' : '失败' }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 工具使用记录 -->
      <div v-if="activeTab === 'tool-usage'" class="tab-content">
        <h2>工具使用记录</h2>
        <div class="filter-section">
          <input type="text" v-model="toolNameFilter" placeholder="按工具名过滤">
          <button @click="fetchToolUsage">搜索</button>
        </div>
        <table class="admin-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>用户名</th>
              <th>工具名称</th>
              <th>使用时间</th>
              <th>IP地址</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="usage in toolUsage" :key="usage.id">
              <td>{{ usage.id }}</td>
              <td>{{ usage.user_id }}</td>
              <td>{{ usage.tool_name }}</td>
              <td>{{ formatDate(usage.usage_time) }}</td>
              <td>{{ usage.ip_address }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

export default {
  name: 'Admin',
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    const activeTab = ref('users')
    const users = ref([])
    const loginRecords = ref([])
    const registerRecords = ref([])
    const toolUsage = ref([])
    const usernameFilter = ref('')
    const toolNameFilter = ref('')
    const emailFilter = ref('')

    // 格式化日期
    const formatDate = (dateString) => {
      const date = new Date(dateString)
      return date.toLocaleString()
    }

    // 获取所有用户
    const fetchUsers = async () => {
      try {
        const response = await fetch('http://localhost:8000/admin/users', {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          users.value = await response.json()
        } else {
          throw new Error('Failed to fetch users')
        }
      } catch (error) {
        console.error('Error fetching users:', error)
        alert('获取用户列表失败，请检查权限')
        router.push('/tools')
      }
    }

    // 获取登录记录
    const fetchLoginRecords = async () => {
      try {
        let url = 'http://localhost:8000/admin/login-records'
        if (usernameFilter.value) {
          url = `http://localhost:8000/admin/users/${usernameFilter.value}/login-records`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          loginRecords.value = await response.json()
        } else {
          throw new Error('Failed to fetch login records')
        }
      } catch (error) {
        console.error('Error fetching login records:', error)
        alert('获取登录记录失败')
      }
    }

    // 获取工具使用记录
    const fetchToolUsage = async () => {
      try {
        let url = 'http://localhost:8000/admin/tool-usage'
        if (toolNameFilter.value) {
          url = `http://localhost:8000/admin/tools/${toolNameFilter.value}/usage`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          toolUsage.value = await response.json()
        } else {
          throw new Error('Failed to fetch tool usage')
        }
      } catch (error) {
        console.error('Error fetching tool usage:', error)
        alert('获取工具使用记录失败')
      }
    }

    // 获取注册记录
    const fetchRegisterRecords = async () => {
      try {
        let url = 'http://localhost:8000/admin/register-records'
        if (usernameFilter.value) {
          url = `http://localhost:8000/admin/users/${usernameFilter.value}/register-records`
        } else if (emailFilter.value) {
          url = `http://localhost:8000/admin/emails/${emailFilter.value}/register-records`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          registerRecords.value = await response.json()
        } else {
          throw new Error('Failed to fetch register records')
        }
      } catch (error) {
        console.error('Error fetching register records:', error)
        alert('获取注册记录失败')
      }
    }

    // 查看用户详情
    const viewUserDetails = (user) => {
      // 可以跳转到用户详情页，这里暂时只显示登录记录
      usernameFilter.value = user.username
      activeTab.value = 'login-records'
      fetchLoginRecords()
    }

    // 初始化数据
    onMounted(() => {
      // 检查是否为管理员
      fetchUsers()
      fetchLoginRecords()
      fetchRegisterRecords()
      fetchToolUsage()
    })

    return {
      activeTab,
      users,
      loginRecords,
      registerRecords,
      toolUsage,
      usernameFilter,
      emailFilter,
      toolNameFilter,
      formatDate,
      fetchUsers,
      fetchLoginRecords,
      fetchRegisterRecords,
      fetchToolUsage,
      viewUserDetails
    }
  }
}
</script>

<style scoped>
.admin-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

h1 {
  color: #333;
  margin-bottom: 20px;
}

.admin-menu {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

.admin-menu button {
  padding: 10px 20px;
  background-color: #4CAF50;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

.admin-menu button:hover {
  background-color: #45a049;
}

.admin-menu button.active {
  background-color: #2E7D32;
}

.tab-content {
  background-color: #f5f5f5;
  padding: 20px;
  border-radius: 8px;
}

.filter-section {
  margin-bottom: 20px;
  display: flex;
  gap: 10px;
}

.filter-section input {
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  flex: 1;
  max-width: 300px;
}

.filter-section button {
  padding: 8px 16px;
  background-color: #2196F3;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.filter-section button:hover {
  background-color: #0b7dda;
}

.admin-table {
  width: 100%;
  border-collapse: collapse;
  background-color: white;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.admin-table th, .admin-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #ddd;
}

.admin-table th {
  background-color: #f2f2f2;
  font-weight: bold;
}

.admin-table tr:hover {
  background-color: #f5f5f5;
}

.status-success {
  color: green;
  font-weight: bold;
}

.status-failed {
  color: red;
  font-weight: bold;
}
</style>
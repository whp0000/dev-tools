<template>
  <div class="admin-container">
    <h1>后台管理</h1>
    
    <el-tabs v-model="activeTab" @tab-change="handleTabChange">
      <el-tab-pane label="用户管理" name="users">
        <div class="tab-content">
          <h2>所有用户</h2>
          <div class="filter-section">
            <input type="text" v-model="usernameFilter" placeholder="按用户名搜索">
            <button @click="fetchUsers">搜索</button>
          </div>
          <div class="table-container">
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
          <div class="pagination">
            <button @click="prevPage('users')" :disabled="currentPages.users === 1">上一页</button>
            <span>第 {{ currentPages.users }} 页，共 {{ totalPages.users }} 页</span>
            <button @click="nextPage('users')" :disabled="currentPages.users >= totalPages.users">下一页</button>
          </div>
        </div>
      </el-tab-pane>
      <el-tab-pane label="登录记录" name="login-records">
        <div class="tab-content">
          <h2>登录记录</h2>
          <div class="filter-section">
            <input type="text" v-model="usernameFilter" placeholder="按用户名过滤">
            <button @click="fetchLoginRecords">搜索</button>
          </div>
          <div class="table-container">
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
                  <td>{{ record.username }}</td>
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
          <div class="pagination">
            <button @click="prevPage('login')" :disabled="currentPages.login === 1">上一页</button>
            <span>第 {{ currentPages.login }} 页，共 {{ totalPages.login }} 页</span>
            <button @click="nextPage('login')" :disabled="currentPages.login >= totalPages.login">下一页</button>
          </div>
        </div>
      </el-tab-pane>
      <el-tab-pane label="注册记录" name="register-records">
        <div class="tab-content">
          <h2>注册记录</h2>
          <div class="filter-section">
            <input type="text" v-model="usernameFilter" placeholder="按用户名过滤">
            <input type="text" v-model="emailFilter" placeholder="按邮箱过滤">
            <button @click="fetchRegisterRecords">搜索</button>
          </div>
          <div class="table-container">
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
          <div class="pagination">
            <button @click="prevPage('register')" :disabled="currentPages.register === 1">上一页</button>
            <span>第 {{ currentPages.register }} 页，共 {{ totalPages.register }} 页</span>
            <button @click="nextPage('register')" :disabled="currentPages.register >= totalPages.register">下一页</button>
          </div>
        </div>
      </el-tab-pane>
      <el-tab-pane label="工具使用记录" name="tool-usage">
        <div class="tab-content">
          <h2>工具使用记录</h2>
          <div class="filter-section">
            <input type="text" v-model="usernameFilter" placeholder="按用户名过滤">
            <input type="text" v-model="toolNameFilter" placeholder="按工具名过滤">
            <button @click="fetchToolUsage">搜索</button>
          </div>
          <div class="table-container">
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
                  <td>{{ usage.username }}</td>
                  <td>{{ usage.tool_name }}</td>
                  <td>{{ formatDate(usage.usage_time) }}</td>
                  <td>{{ usage.ip_address }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="pagination">
            <button @click="prevPage('tool')" :disabled="currentPages.tool === 1">上一页</button>
            <span>第 {{ currentPages.tool }} 页，共 {{ totalPages.tool }} 页</span>
            <button @click="nextPage('tool')" :disabled="currentPages.tool >= totalPages.tool">下一页</button>
          </div>
        </div>
      </el-tab-pane>
    </el-tabs>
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
    
    // 数据列表
    const users = ref([])
    const loginRecords = ref([])
    const registerRecords = ref([])
    const toolUsage = ref([])
    
    // 过滤条件
    const usernameFilter = ref('')
    const toolNameFilter = ref('')
    const emailFilter = ref('')
    
    // 分页参数
    const pageSize = ref(20)
    const currentPages = ref({
      users: 1,
      login: 1,
      register: 1,
      tool: 1
    })
    const totalPages = ref({
      users: 1,
      login: 1,
      register: 1,
      tool: 1
    })
    
    // 格式化日期
    const formatDate = (dateString) => {
      const date = new Date(dateString)
      return date.toLocaleString()
    }

    // 获取所有用户
    const fetchUsers = async () => {
      try {
        let url = `/api/admin/users?skip=${(currentPages.value.users - 1) * pageSize.value}&limit=${pageSize.value}`
        
        // 添加用户名过滤条件
        if (usernameFilter.value) {
          url += `&username=${encodeURIComponent(usernameFilter.value)}`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          const result = await response.json()
          users.value = result.items
          totalPages.value.users = Math.ceil(result.total / pageSize.value) || 1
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
        let url = `/api/admin/login-records?skip=${(currentPages.value.login - 1) * pageSize.value}&limit=${pageSize.value}`
        
        // 添加用户名过滤条件
        if (usernameFilter.value) {
          url += `&username=${encodeURIComponent(usernameFilter.value)}`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          const result = await response.json()
          loginRecords.value = result.items
          totalPages.value.login = Math.ceil(result.total / pageSize.value) || 1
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
        let url = `/api/admin/tool-usage?skip=${(currentPages.value.tool - 1) * pageSize.value}&limit=${pageSize.value}`
        
        // 添加用户名过滤条件
        if (usernameFilter.value) {
          url += `&username=${encodeURIComponent(usernameFilter.value)}`
        }
        
        // 添加工具名过滤条件
        if (toolNameFilter.value) {
          url += `&tool_name=${encodeURIComponent(toolNameFilter.value)}`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          const result = await response.json()
          toolUsage.value = result.items
          totalPages.value.tool = Math.ceil(result.total / pageSize.value) || 1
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
        let url = `/api/admin/register-records?skip=${(currentPages.value.register - 1) * pageSize.value}&limit=${pageSize.value}`
        
        // 添加用户名过滤条件
        if (usernameFilter.value) {
          url += `&username=${encodeURIComponent(usernameFilter.value)}`
        }
        
        // 添加邮箱过滤条件
        if (emailFilter.value) {
          url += `&email=${encodeURIComponent(emailFilter.value)}`
        }
        
        const response = await fetch(url, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          const result = await response.json()
          registerRecords.value = result.items
          totalPages.value.register = Math.ceil(result.total / pageSize.value) || 1
        } else {
          throw new Error('Failed to fetch register records')
        }
      } catch (error) {
        console.error('Error fetching register records:', error)
        alert('获取注册记录失败')
      }
    }
    
    // 上一页
    const prevPage = (tab) => {
      if (currentPages.value[tab] > 1) {
        currentPages.value[tab]--
        // 根据当前标签页重新获取数据
        switch (tab) {
          case 'users':
            fetchUsers()
            break
          case 'login':
            fetchLoginRecords()
            break
          case 'register':
            fetchRegisterRecords()
            break
          case 'tool':
            fetchToolUsage()
            break
        }
      }
    }
    
    // 下一页
    const nextPage = (tab) => {
      if (currentPages.value[tab] < totalPages.value[tab]) {
        currentPages.value[tab]++
        // 根据当前标签页重新获取数据
        switch (tab) {
          case 'users':
            fetchUsers()
            break
          case 'login':
            fetchLoginRecords()
            break
          case 'register':
            fetchRegisterRecords()
            break
          case 'tool':
            fetchToolUsage()
            break
        }
      }
    }

    // 处理标签页切换事件
    const handleTabChange = (tabName) => {
      // 切换到对应标签页时获取数据
      switch (tabName) {
        case 'users':
          fetchUsers()
          break
        case 'login-records':
          fetchLoginRecords()
          break
        case 'register-records':
          fetchRegisterRecords()
          break
        case 'tool-usage':
          fetchToolUsage()
          break
      }
    }

    // 查看用户详情
    const viewUserDetails = (user) => {
      // 可以跳转到用户详情页，这里暂时只显示登录记录
      usernameFilter.value = user.username
      activeTab.value = 'login-records'
      currentPages.value.login = 1
      fetchLoginRecords()
    }

    // 初始化数据
    onMounted(() => {
      // 检查是否为管理员，只获取当前激活标签页的数据
      handleTabChange(activeTab.value)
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
      currentPages,
      totalPages,
      formatDate,
      fetchUsers,
      fetchLoginRecords,
      fetchRegisterRecords,
      fetchToolUsage,
      viewUserDetails,
      prevPage,
      nextPage,
      handleTabChange
    }
  }
}
</script>

<style scoped>
.admin-container {
  max-width: 1200px;
  max-height: calc(100vh - 40px);
  margin: 0 auto;
  padding: 20px;
  overflow-y: auto;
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

.table-container {
  overflow-x: auto;
  border: 1px solid #ddd;
  border-radius: 4px;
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
  min-width: 100px;
}

.admin-table th {
  background-color: #f2f2f2;
  font-weight: bold;
  position: sticky;
  top: 0;
  z-index: 10;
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

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
}

.pagination button {
  padding: 8px 16px;
  background-color: #2196F3;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.pagination button:hover:not(:disabled) {
  background-color: #0b7dda;
}

.pagination button:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}

.pagination span {
  font-size: 14px;
  color: #666;
}
</style>
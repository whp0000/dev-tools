<template>
  <div class="coming-soon-container">
    <div class="coming-soon-card">
      <h2>功能开发中</h2>
      <p>该功能正在开发中，敬请期待！</p>
      <div class="coming-soon-icon">🔧</div>
      <button @click="goBack" class="btn-primary">返回工具列表</button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const goBack = () => {
  router.push('/tools')
}
</script>

<style scoped>
.coming-soon-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 80vh;
  padding: 20px;
}

.coming-soon-card {
  background: white;
  padding: 60px 40px;
  border-radius: 16px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  text-align: center;
  max-width: 400px;
  width: 100%;
}

.coming-soon-card h2 {
  font-size: 28px;
  color: #333;
  margin-bottom: 20px;
}

.coming-soon-card p {
  color: #666;
  font-size: 18px;
  margin-bottom: 40px;
}

.coming-soon-icon {
  font-size: 80px;
  margin-bottom: 40px;
  animation: bounce 2s infinite;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 12px 30px;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% {
    transform: translateY(0);
  }
  40% {
    transform: translateY(-20px);
  }
  60% {
    transform: translateY(-10px);
  }
}
</style>
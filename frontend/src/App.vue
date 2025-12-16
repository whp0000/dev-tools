<template>
  <div id="app">
    <router-view />
    <footer class="footer">
      <div class="footer-content">
        <p>
          <span class="version-info">
            前端 v{{ versionStore.frontendVersion }} | 后端 v{{ versionStore.backendVersion || '加载中...' }}
          </span>
          &nbsp;|&nbsp;
          <span>黑ICP备2022003877号</span>
        </p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { useVersionStore } from './stores/versionStore'

const versionStore = useVersionStore()
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  color: #333;
}

#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.footer {
  background-color: rgba(0, 0, 0, 0.1);
  text-align: center;
  padding: 10px 0;
  margin-top: auto;
  color: rgba(255, 255, 255, 0.8);
  font-size: 14px;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}
</style>

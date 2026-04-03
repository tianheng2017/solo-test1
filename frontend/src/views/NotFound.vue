<template>
  <div class="not-found">
    <h1>404</h1>
    <h2>页面不存在</h2>
    <p>您访问的页面不存在，请返回首页</p>
    <lay-button type="primary" @click="goHome">返回首页</lay-button>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const goHome = () => {
  router.push('/')
}
</script>

<style scoped>
.not-found {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  text-align: center;
}

.not-found h1 {
  font-size: 100px;
  font-weight: bold;
  color: #1890ff;
  margin-bottom: 20px;
}

.not-found h2 {
  font-size: 30px;
  color: #333;
  margin-bottom: 20px;
}

.not-found p {
  font-size: 16px;
  color: #666;
  margin-bottom: 30px;
}
</style>
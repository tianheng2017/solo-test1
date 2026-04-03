<template>
  <div class="login-container">
    <div class="login-form">
      <h2>后台管理系统</h2>
      <lay-form @submit="handleLogin">
        <lay-form-item label="用户名">
          <lay-input v-model="form.username" placeholder="请输入用户名"></lay-input>
        </lay-form-item>
        <lay-form-item label="密码">
          <lay-input v-model="form.password" type="password" placeholder="请输入密码"></lay-input>
        </lay-form-item>
        <lay-form-item>
          <lay-button type="primary" native-type="submit" block>登录</lay-button>
        </lay-form-item>
      </lay-form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const form = ref({
  username: 'admin',
  password: '123456'
})

const handleLogin = async (e) => {
  e.preventDefault()
  try {
    const response = await axios.post('/api/login', form.value)
    localStorage.setItem('token', response.data.token)
    router.push('/dashboard')
  } catch (error) {
    console.error('登录失败:', error)
  }
}
</script>

<style scoped>
.login-container {
  width: 100%;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.login-form {
  width: 400px;
  padding: 40px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.login-form h2 {
  text-align: center;
  margin-bottom: 30px;
  color: #333;
}
</style>
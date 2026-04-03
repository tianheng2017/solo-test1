<template>
  <div class="log-management">
    <h1>日志管理</h1>
    <lay-card shadow>
      <template #title>
        <div class="card-header">
          <span>操作日志</span>
        </div>
      </template>
      <lay-table :data="operationLogs" :loading="loading">
        <lay-table-column prop="id" label="ID" width="80"></lay-table-column>
        <lay-table-column prop="username" label="用户名"></lay-table-column>
        <lay-table-column prop="action" label="操作"></lay-table-column>
        <lay-table-column prop="resource" label="资源"></lay-table-column>
        <lay-table-column prop="ip" label="IP地址"></lay-table-column>
        <lay-table-column prop="created_at" label="操作时间" width="180"></lay-table-column>
      </lay-table>
      <div class="pagination">
        <lay-pagination
          v-model:current="operationCurrentPage"
          v-model:limit="pageSize"
          :total="operationTotal"
          @change="getOperationLogs"
        ></lay-pagination>
      </div>
    </lay-card>

    <lay-card shadow style="margin-top: 20px;">
      <template #title>
        <div class="card-header">
          <span>登录日志</span>
        </div>
      </template>
      <lay-table :data="loginLogs" :loading="loading">
        <lay-table-column prop="id" label="ID" width="80"></lay-table-column>
        <lay-table-column prop="username" label="用户名"></lay-table-column>
        <lay-table-column prop="ip" label="IP地址"></lay-table-column>
        <lay-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <lay-badge :type="row.status ? 'success' : 'danger'">
              {{ row.status ? '成功' : '失败' }}
            </lay-badge>
          </template>
        </lay-table-column>
        <lay-table-column prop="message" label="消息"></lay-table-column>
        <lay-table-column prop="created_at" label="登录时间" width="180"></lay-table-column>
      </lay-table>
      <div class="pagination">
        <lay-pagination
          v-model:current="loginCurrentPage"
          v-model:limit="pageSize"
          :total="loginTotal"
          @change="getLoginLogs"
        ></lay-pagination>
      </div>
    </lay-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const operationLogs = ref([])
const loginLogs = ref([])
const loading = ref(false)
const operationCurrentPage = ref(1)
const loginCurrentPage = ref(1)
const pageSize = ref(10)
const operationTotal = ref(0)
const loginTotal = ref(0)

// 获取操作日志
const getOperationLogs = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/operation-logs', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    operationLogs.value = response.data
    operationTotal.value = response.data.length
  } catch (error) {
    console.error('获取操作日志失败:', error)
  } finally {
    loading.value = false
  }
}

// 获取登录日志
const getLoginLogs = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/login-logs', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    loginLogs.value = response.data
    loginTotal.value = response.data.length
  } catch (error) {
    console.error('获取登录日志失败:', error)
  } finally {
    loading.value = false
  }
}

// 初始化
onMounted(() => {
  getOperationLogs()
  getLoginLogs()
})
</script>

<style scoped>
.log-management {
  padding: 20px;
}

.log-management h1 {
  margin-bottom: 30px;
  color: #333;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>
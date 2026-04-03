<template>
  <div class="config-management">
    <h1>系统配置</h1>
    <lay-card shadow>
      <template #title>
        <div class="card-header">
          <span>配置列表</span>
          <lay-button type="primary" @click="openAddDialog">添加配置</lay-button>
        </div>
      </template>
      <lay-table :data="configs" :loading="loading">
        <lay-table-column prop="id" label="ID" width="80"></lay-table-column>
        <lay-table-column prop="key" label="配置键"></lay-table-column>
        <lay-table-column prop="value" label="配置值"></lay-table-column>
        <lay-table-column prop="name" label="配置名称"></lay-table-column>
        <lay-table-column prop="type" label="类型" width="100"></lay-table-column>
        <lay-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <lay-switch v-model="row.status" @change="updateConfigStatus(row)"></lay-switch>
          </template>
        </lay-table-column>
        <lay-table-column prop="created_at" label="创建时间" width="180"></lay-table-column>
        <lay-table-column label="操作" width="150">
          <template #default="{ row }">
            <lay-button type="primary" size="sm" @click="openEditDialog(row)">编辑</lay-button>
            <lay-button type="danger" size="sm" @click="deleteConfig(row.id)">删除</lay-button>
          </template>
        </lay-table-column>
      </lay-table>
      <div class="pagination">
        <lay-pagination
          v-model:current="currentPage"
          v-model:limit="pageSize"
          :total="total"
          @change="getConfigs"
        ></lay-pagination>
      </div>
    </lay-card>

    <!-- 添加配置对话框 -->
    <lay-dialog v-model="addDialogVisible" title="添加配置">
      <lay-form :model="form" @submit="addConfig">
        <lay-form-item label="配置键">
          <lay-input v-model="form.key" placeholder="请输入配置键"></lay-input>
        </lay-form-item>
        <lay-form-item label="配置值">
          <lay-input v-model="form.value" placeholder="请输入配置值"></lay-input>
        </lay-form-item>
        <lay-form-item label="配置名称">
          <lay-input v-model="form.name" placeholder="请输入配置名称"></lay-input>
        </lay-form-item>
        <lay-form-item label="描述">
          <lay-textarea v-model="form.description" placeholder="请输入描述"></lay-textarea>
        </lay-form-item>
        <lay-form-item label="类型">
          <lay-input v-model="form.type" placeholder="请输入类型"></lay-input>
        </lay-form-item>
        <lay-form-item label="状态">
          <lay-switch v-model="form.status"></lay-switch>
        </lay-form-item>
        <lay-form-item>
          <lay-button type="primary" native-type="submit">提交</lay-button>
          <lay-button @click="addDialogVisible = false">取消</lay-button>
        </lay-form-item>
      </lay-form>
    </lay-dialog>

    <!-- 编辑配置对话框 -->
    <lay-dialog v-model="editDialogVisible" title="编辑配置">
      <lay-form :model="form" @submit="updateConfig">
        <lay-form-item label="配置键">
          <lay-input v-model="form.key" placeholder="请输入配置键"></lay-input>
        </lay-form-item>
        <lay-form-item label="配置值">
          <lay-input v-model="form.value" placeholder="请输入配置值"></lay-input>
        </lay-form-item>
        <lay-form-item label="配置名称">
          <lay-input v-model="form.name" placeholder="请输入配置名称"></lay-input>
        </lay-form-item>
        <lay-form-item label="描述">
          <lay-textarea v-model="form.description" placeholder="请输入描述"></lay-textarea>
        </lay-form-item>
        <lay-form-item label="类型">
          <lay-input v-model="form.type" placeholder="请输入类型"></lay-input>
        </lay-form-item>
        <lay-form-item label="状态">
          <lay-switch v-model="form.status"></lay-switch>
        </lay-form-item>
        <lay-form-item>
          <lay-button type="primary" native-type="submit">提交</lay-button>
          <lay-button @click="editDialogVisible = false">取消</lay-button>
        </lay-form-item>
      </lay-form>
    </lay-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const configs = ref([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const form = ref({
  key: '',
  value: '',
  name: '',
  description: '',
  type: 'string',
  status: true
})

// 获取配置列表
const getConfigs = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/configs', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    configs.value = response.data
    total.value = response.data.length
  } catch (error) {
    console.error('获取配置列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 打开添加配置对话框
const openAddDialog = () => {
  form.value = {
    key: '',
    value: '',
    name: '',
    description: '',
    type: 'string',
    status: true
  }
  addDialogVisible.value = true
}

// 打开编辑配置对话框
const openEditDialog = (row) => {
  form.value = {
    ...row
  }
  editDialogVisible.value = true
}

// 添加配置
const addConfig = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.post('/api/configs', form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    addDialogVisible.value = false
    getConfigs()
  } catch (error) {
    console.error('添加配置失败:', error)
  }
}

// 更新配置
const updateConfig = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/configs/${form.value.id}`, form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    editDialogVisible.value = false
    getConfigs()
  } catch (error) {
    console.error('更新配置失败:', error)
  }
}

// 更新配置状态
const updateConfigStatus = async (row) => {
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/configs/${row.id}`, { status: row.status }, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
  } catch (error) {
    console.error('更新配置状态失败:', error)
    row.status = !row.status // 恢复原状态
  }
}

// 删除配置
const deleteConfig = async (id) => {
  if (confirm('确定要删除这个配置吗？')) {
    try {
      const token = localStorage.getItem('token')
      await axios.delete(`/api/configs/${id}`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      })
      getConfigs()
    } catch (error) {
      console.error('删除配置失败:', error)
    }
  }
}

// 初始化
onMounted(() => {
  getConfigs()
})
</script>

<style scoped>
.config-management {
  padding: 20px;
}

.config-management h1 {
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
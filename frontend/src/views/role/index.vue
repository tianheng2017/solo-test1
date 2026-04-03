<template>
  <div class="role-management">
    <h1>角色管理</h1>
    <lay-card shadow>
      <template #title>
        <div class="card-header">
          <span>角色列表</span>
          <lay-button type="primary" @click="openAddDialog">添加角色</lay-button>
        </div>
      </template>
      <lay-table :data="roles" :loading="loading">
        <lay-table-column prop="id" label="ID" width="80"></lay-table-column>
        <lay-table-column prop="name" label="角色名称"></lay-table-column>
        <lay-table-column prop="code" label="角色编码"></lay-table-column>
        <lay-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <lay-switch v-model="row.status" @change="updateRoleStatus(row)"></lay-switch>
          </template>
        </lay-table-column>
        <lay-table-column prop="created_at" label="创建时间" width="180"></lay-table-column>
        <lay-table-column label="操作" width="150">
          <template #default="{ row }">
            <lay-button type="primary" size="sm" @click="openEditDialog(row)">编辑</lay-button>
            <lay-button type="danger" size="sm" @click="deleteRole(row.id)">删除</lay-button>
          </template>
        </lay-table-column>
      </lay-table>
      <div class="pagination">
        <lay-pagination
          v-model:current="currentPage"
          v-model:limit="pageSize"
          :total="total"
          @change="getRoles"
        ></lay-pagination>
      </div>
    </lay-card>

    <!-- 添加角色对话框 -->
    <lay-dialog v-model="addDialogVisible" title="添加角色">
      <lay-form :model="form" @submit="addRole">
        <lay-form-item label="角色名称">
          <lay-input v-model="form.name" placeholder="请输入角色名称"></lay-input>
        </lay-form-item>
        <lay-form-item label="角色编码">
          <lay-input v-model="form.code" placeholder="请输入角色编码"></lay-input>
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

    <!-- 编辑角色对话框 -->
    <lay-dialog v-model="editDialogVisible" title="编辑角色">
      <lay-form :model="form" @submit="updateRole">
        <lay-form-item label="角色名称">
          <lay-input v-model="form.name" placeholder="请输入角色名称"></lay-input>
        </lay-form-item>
        <lay-form-item label="角色编码">
          <lay-input v-model="form.code" placeholder="请输入角色编码"></lay-input>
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

const roles = ref([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const form = ref({
  name: '',
  code: '',
  status: true
})

// 获取角色列表
const getRoles = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/roles', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    roles.value = response.data
    total.value = response.data.length
  } catch (error) {
    console.error('获取角色列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 打开添加角色对话框
const openAddDialog = () => {
  form.value = {
    name: '',
    code: '',
    status: true
  }
  addDialogVisible.value = true
}

// 打开编辑角色对话框
const openEditDialog = (row) => {
  form.value = {
    ...row
  }
  editDialogVisible.value = true
}

// 添加角色
const addRole = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.post('/api/roles', form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    addDialogVisible.value = false
    getRoles()
  } catch (error) {
    console.error('添加角色失败:', error)
  }
}

// 更新角色
const updateRole = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/roles/${form.value.id}`, form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    editDialogVisible.value = false
    getRoles()
  } catch (error) {
    console.error('更新角色失败:', error)
  }
}

// 更新角色状态
const updateRoleStatus = async (row) => {
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/roles/${row.id}`, { status: row.status }, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
  } catch (error) {
    console.error('更新角色状态失败:', error)
    row.status = !row.status // 恢复原状态
  }
}

// 删除角色
const deleteRole = async (id) => {
  if (confirm('确定要删除这个角色吗？')) {
    try {
      const token = localStorage.getItem('token')
      await axios.delete(`/api/roles/${id}`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      })
      getRoles()
    } catch (error) {
      console.error('删除角色失败:', error)
    }
  }
}

// 初始化
onMounted(() => {
  getRoles()
})
</script>

<style scoped>
.role-management {
  padding: 20px;
}

.role-management h1 {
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
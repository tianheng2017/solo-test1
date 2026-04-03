<template>
  <div class="user-management">
    <h1>用户管理</h1>
    <lay-card shadow>
      <template #title>
        <div class="card-header">
          <span>用户列表</span>
          <lay-button type="primary" @click="openAddDialog">添加用户</lay-button>
        </div>
      </template>
      <lay-table :data="users" :loading="loading">
        <lay-table-column prop="id" label="ID" width="80"></lay-table-column>
        <lay-table-column prop="username" label="用户名"></lay-table-column>
        <lay-table-column prop="name" label="姓名"></lay-table-column>
        <lay-table-column prop="email" label="邮箱"></lay-table-column>
        <lay-table-column prop="phone" label="电话"></lay-table-column>
        <lay-table-column prop="role.name" label="角色"></lay-table-column>
        <lay-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <lay-switch v-model="row.status" @change="updateUserStatus(row)"></lay-switch>
          </template>
        </lay-table-column>
        <lay-table-column prop="created_at" label="创建时间" width="180"></lay-table-column>
        <lay-table-column label="操作" width="150">
          <template #default="{ row }">
            <lay-button type="primary" size="sm" @click="openEditDialog(row)">编辑</lay-button>
            <lay-button type="danger" size="sm" @click="deleteUser(row.id)">删除</lay-button>
          </template>
        </lay-table-column>
      </lay-table>
      <div class="pagination">
        <lay-pagination
          v-model:current="currentPage"
          v-model:limit="pageSize"
          :total="total"
          @change="getUsers"
        ></lay-pagination>
      </div>
    </lay-card>

    <!-- 添加用户对话框 -->
    <lay-dialog v-model="addDialogVisible" title="添加用户">
      <lay-form :model="form" @submit="addUser">
        <lay-form-item label="用户名">
          <lay-input v-model="form.username" placeholder="请输入用户名"></lay-input>
        </lay-form-item>
        <lay-form-item label="密码">
          <lay-input v-model="form.password" type="password" placeholder="请输入密码"></lay-input>
        </lay-form-item>
        <lay-form-item label="姓名">
          <lay-input v-model="form.name" placeholder="请输入姓名"></lay-input>
        </lay-form-item>
        <lay-form-item label="邮箱">
          <lay-input v-model="form.email" placeholder="请输入邮箱"></lay-input>
        </lay-form-item>
        <lay-form-item label="电话">
          <lay-input v-model="form.phone" placeholder="请输入电话"></lay-input>
        </lay-form-item>
        <lay-form-item label="角色">
          <lay-select v-model="form.role_id" placeholder="请选择角色">
            <lay-option v-for="role in roles" :key="role.id" :value="role.id" :label="role.name"></lay-option>
          </lay-select>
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

    <!-- 编辑用户对话框 -->
    <lay-dialog v-model="editDialogVisible" title="编辑用户">
      <lay-form :model="form" @submit="updateUser">
        <lay-form-item label="用户名">
          <lay-input v-model="form.username" placeholder="请输入用户名"></lay-input>
        </lay-form-item>
        <lay-form-item label="密码">
          <lay-input v-model="form.password" type="password" placeholder="请输入密码（留空则不修改）"></lay-input>
        </lay-form-item>
        <lay-form-item label="姓名">
          <lay-input v-model="form.name" placeholder="请输入姓名"></lay-input>
        </lay-form-item>
        <lay-form-item label="邮箱">
          <lay-input v-model="form.email" placeholder="请输入邮箱"></lay-input>
        </lay-form-item>
        <lay-form-item label="电话">
          <lay-input v-model="form.phone" placeholder="请输入电话"></lay-input>
        </lay-form-item>
        <lay-form-item label="角色">
          <lay-select v-model="form.role_id" placeholder="请选择角色">
            <lay-option v-for="role in roles" :key="role.id" :value="role.id" :label="role.name"></lay-option>
          </lay-select>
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

const users = ref([])
const roles = ref([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const form = ref({
  username: '',
  password: '',
  name: '',
  email: '',
  phone: '',
  role_id: '',
  status: true
})

// 获取用户列表
const getUsers = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/users', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    users.value = response.data
    total.value = response.data.length
  } catch (error) {
    console.error('获取用户列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 获取角色列表
const getRoles = async () => {
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/roles', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    roles.value = response.data
  } catch (error) {
    console.error('获取角色列表失败:', error)
  }
}

// 打开添加用户对话框
const openAddDialog = () => {
  form.value = {
    username: '',
    password: '',
    name: '',
    email: '',
    phone: '',
    role_id: '',
    status: true
  }
  addDialogVisible.value = true
}

// 打开编辑用户对话框
const openEditDialog = (row) => {
  form.value = {
    ...row,
    role_id: row.role_id
  }
  editDialogVisible.value = true
}

// 添加用户
const addUser = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.post('/api/users', form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    addDialogVisible.value = false
    getUsers()
  } catch (error) {
    console.error('添加用户失败:', error)
  }
}

// 更新用户
const updateUser = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/users/${form.value.id}`, form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    editDialogVisible.value = false
    getUsers()
  } catch (error) {
    console.error('更新用户失败:', error)
  }
}

// 更新用户状态
const updateUserStatus = async (row) => {
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/users/${row.id}`, { status: row.status }, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
  } catch (error) {
    console.error('更新用户状态失败:', error)
    row.status = !row.status // 恢复原状态
  }
}

// 删除用户
const deleteUser = async (id) => {
  if (confirm('确定要删除这个用户吗？')) {
    try {
      const token = localStorage.getItem('token')
      await axios.delete(`/api/users/${id}`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      })
      getUsers()
    } catch (error) {
      console.error('删除用户失败:', error)
    }
  }
}

// 初始化
onMounted(() => {
  getUsers()
  getRoles()
})
</script>

<style scoped>
.user-management {
  padding: 20px;
}

.user-management h1 {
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
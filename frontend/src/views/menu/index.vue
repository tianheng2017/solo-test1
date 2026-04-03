<template>
  <div class="menu-management">
    <h1>菜单管理</h1>
    <lay-card shadow>
      <template #title>
        <div class="card-header">
          <span>菜单列表</span>
          <lay-button type="primary" @click="openAddDialog">添加菜单</lay-button>
        </div>
      </template>
      <lay-table :data="menus" :loading="loading">
        <lay-table-column prop="id" label="ID" width="80"></lay-table-column>
        <lay-table-column prop="name" label="菜单名称"></lay-table-column>
        <lay-table-column prop="path" label="路径"></lay-table-column>
        <lay-table-column prop="component" label="组件"></lay-table-column>
        <lay-table-column prop="icon" label="图标"></lay-table-column>
        <lay-table-column prop="parent_id" label="父菜单ID" width="100"></lay-table-column>
        <lay-table-column prop="order" label="排序" width="80"></lay-table-column>
        <lay-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <lay-switch v-model="row.status" @change="updateMenuStatus(row)"></lay-switch>
          </template>
        </lay-table-column>
        <lay-table-column label="操作" width="150">
          <template #default="{ row }">
            <lay-button type="primary" size="sm" @click="openEditDialog(row)">编辑</lay-button>
            <lay-button type="danger" size="sm" @click="deleteMenu(row.id)">删除</lay-button>
          </template>
        </lay-table-column>
      </lay-table>
      <div class="pagination">
        <lay-pagination
          v-model:current="currentPage"
          v-model:limit="pageSize"
          :total="total"
          @change="getMenus"
        ></lay-pagination>
      </div>
    </lay-card>

    <!-- 添加菜单对话框 -->
    <lay-dialog v-model="addDialogVisible" title="添加菜单">
      <lay-form :model="form" @submit="addMenu">
        <lay-form-item label="菜单名称">
          <lay-input v-model="form.name" placeholder="请输入菜单名称"></lay-input>
        </lay-form-item>
        <lay-form-item label="路径">
          <lay-input v-model="form.path" placeholder="请输入路径"></lay-input>
        </lay-form-item>
        <lay-form-item label="组件">
          <lay-input v-model="form.component" placeholder="请输入组件"></lay-input>
        </lay-form-item>
        <lay-form-item label="图标">
          <lay-input v-model="form.icon" placeholder="请输入图标"></lay-input>
        </lay-form-item>
        <lay-form-item label="父菜单">
          <lay-select v-model="form.parent_id" placeholder="请选择父菜单">
            <lay-option value="" label="无"></lay-option>
            <lay-option v-for="menu in menus" :key="menu.id" :value="menu.id" :label="menu.name"></lay-option>
          </lay-select>
        </lay-form-item>
        <lay-form-item label="排序">
          <lay-input v-model="form.order" type="number" placeholder="请输入排序"></lay-input>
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

    <!-- 编辑菜单对话框 -->
    <lay-dialog v-model="editDialogVisible" title="编辑菜单">
      <lay-form :model="form" @submit="updateMenu">
        <lay-form-item label="菜单名称">
          <lay-input v-model="form.name" placeholder="请输入菜单名称"></lay-input>
        </lay-form-item>
        <lay-form-item label="路径">
          <lay-input v-model="form.path" placeholder="请输入路径"></lay-input>
        </lay-form-item>
        <lay-form-item label="组件">
          <lay-input v-model="form.component" placeholder="请输入组件"></lay-input>
        </lay-form-item>
        <lay-form-item label="图标">
          <lay-input v-model="form.icon" placeholder="请输入图标"></lay-input>
        </lay-form-item>
        <lay-form-item label="父菜单">
          <lay-select v-model="form.parent_id" placeholder="请选择父菜单">
            <lay-option value="" label="无"></lay-option>
            <lay-option v-for="menu in menus" :key="menu.id" :value="menu.id" :label="menu.name"></lay-option>
          </lay-select>
        </lay-form-item>
        <lay-form-item label="排序">
          <lay-input v-model="form.order" type="number" placeholder="请输入排序"></lay-input>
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

const menus = ref([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const form = ref({
  name: '',
  path: '',
  component: '',
  icon: '',
  parent_id: '',
  order: 0,
  status: true
})

// 获取菜单列表
const getMenus = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    const response = await axios.get('/api/menus', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    menus.value = response.data
    total.value = response.data.length
  } catch (error) {
    console.error('获取菜单列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 打开添加菜单对话框
const openAddDialog = () => {
  form.value = {
    name: '',
    path: '',
    component: '',
    icon: '',
    parent_id: '',
    order: 0,
    status: true
  }
  addDialogVisible.value = true
}

// 打开编辑菜单对话框
const openEditDialog = (row) => {
  form.value = {
    ...row
  }
  editDialogVisible.value = true
}

// 添加菜单
const addMenu = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.post('/api/menus', form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    addDialogVisible.value = false
    getMenus()
  } catch (error) {
    console.error('添加菜单失败:', error)
  }
}

// 更新菜单
const updateMenu = async (e) => {
  e.preventDefault()
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/menus/${form.value.id}`, form.value, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
    editDialogVisible.value = false
    getMenus()
  } catch (error) {
    console.error('更新菜单失败:', error)
  }
}

// 更新菜单状态
const updateMenuStatus = async (row) => {
  try {
    const token = localStorage.getItem('token')
    await axios.put(`/api/menus/${row.id}`, { status: row.status }, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
  } catch (error) {
    console.error('更新菜单状态失败:', error)
    row.status = !row.status // 恢复原状态
  }
}

// 删除菜单
const deleteMenu = async (id) => {
  if (confirm('确定要删除这个菜单吗？')) {
    try {
      const token = localStorage.getItem('token')
      await axios.delete(`/api/menus/${id}`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      })
      getMenus()
    } catch (error) {
      console.error('删除菜单失败:', error)
    }
  }
}

// 初始化
onMounted(() => {
  getMenus()
})
</script>

<style scoped>
.menu-management {
  padding: 20px;
}

.menu-management h1 {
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
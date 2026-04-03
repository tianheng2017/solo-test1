<template>
  <div class="dashboard">
    <h1>欢迎使用后台管理系统</h1>
    <div class="stats">
      <lay-card shadow>
        <template #title>
          <i class="layui-icon layui-icon-user"></i> 用户管理
        </template>
        <div class="stat-item">
          <div class="stat-value">100</div>
          <div class="stat-desc">总用户数</div>
        </div>
      </lay-card>
      <lay-card shadow>
        <template #title>
          <i class="layui-icon layui-icon-group"></i> 角色管理
        </template>
        <div class="stat-item">
          <div class="stat-value">10</div>
          <div class="stat-desc">角色数量</div>
        </div>
      </lay-card>
      <lay-card shadow>
        <template #title>
          <i class="layui-icon layui-icon-menu"></i> 菜单管理
        </template>
        <div class="stat-item">
          <div class="stat-value">50</div>
          <div class="stat-desc">菜单数量</div>
        </div>
      </lay-card>
      <lay-card shadow>
        <template #title>
          <i class="layui-icon layui-icon-log"></i> 操作日志
        </template>
        <div class="stat-item">
          <div class="stat-value">1000</div>
          <div class="stat-desc">今日操作</div>
        </div>
      </lay-card>
    </div>
  </div>
</template>

<script setup>

</script>

<style scoped>
.dashboard {
  padding: 20px;
}

.dashboard h1 {
  margin-bottom: 30px;
  color: #333;
}

.stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.stat-item {
  text-align: center;
  padding: 20px 0;
}

.stat-value {
  font-size: 36px;
  font-weight: bold;
  color: #1890ff;
  margin-bottom: 10px;
}

.stat-desc {
  font-size: 14px;
  color: #666;
}
</style>
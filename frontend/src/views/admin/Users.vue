<template>
  <div>
    <h2 style="margin-top:0;color:#303133">用户管理</h2>

    <el-card shadow="never">
      <div style="margin-bottom:16px;display:flex;gap:12px">
        <el-input v-model="keyword" placeholder="搜索用户名/姓名" style="width:250px" clearable @clear="loadUsers" @keyup.enter="loadUsers">
          <template #prefix><el-icon><Search /></el-icon></template>
        </el-input>
        <el-button type="primary" @click="loadUsers">搜索</el-button>
      </div>

      <el-table :data="users" style="width:100%" v-loading="loading" stripe border>
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column prop="username" label="用户名" width="130" />
        <el-table-column prop="real_name" label="姓名" width="120">
          <template #default="{ row }">{{ row.real_name || '-' }}</template>
        </el-table-column>
        <el-table-column prop="gender" label="性别" width="70" align="center">
          <template #default="{ row }">{{ row.gender === 'male' ? '男' : '女' }}</template>
        </el-table-column>
        <el-table-column prop="phone" label="手机号" width="130">
          <template #default="{ row }">{{ row.phone || '-' }}</template>
        </el-table-column>
        <el-table-column prop="role" label="角色" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="row.role === 'admin' ? 'danger' : ''">{{ row.role === 'admin' ? '管理员' : '用户' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="注册时间" width="170">
          <template #default="{ row }">{{ row.created_at?.replace('T', ' ').slice(0, 19) }}</template>
        </el-table-column>
        <el-table-column label="操作" align="center">
          <template #default="{ row }">
            <el-button v-if="row.role !== 'admin'" type="warning" link size="small" @click="setAdmin(row)">设为管理员</el-button>
            <el-button v-else type="info" link size="small" @click="setUser(row)">取消管理员</el-button>
            <el-button type="primary" link size="small" @click="resetPwd(row)">重置密码</el-button>
            <el-popconfirm title="确定删除该用户？" @confirm="handleDelete(row.id)">
              <template #reference>
                <el-button type="danger" link size="small">删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Search } from '@element-plus/icons-vue'
import { adminApi } from '../../api'

const loading = ref(false)
const users = ref([])
const keyword = ref('')

async function loadUsers() {
  loading.value = true
  try {
    const res = await adminApi.listUsers(keyword.value || undefined)
    users.value = res.data
  } catch {}
  loading.value = false
}

async function setAdmin(row) {
  await adminApi.updateUser(row.id, 'admin')
  ElMessage.success('已设为管理员')
  loadUsers()
}

async function setUser(row) {
  await adminApi.updateUser(row.id, 'user')
  ElMessage.success('已取消管理员')
  loadUsers()
}

async function resetPwd(row) {
  await adminApi.resetPassword(row.id)
  ElMessage.success(`${row.username} 的密码已重置为 123456`)
}

async function handleDelete(id) {
  try {
    await adminApi.deleteUser(id)
    ElMessage.success('用户已删除')
    loadUsers()
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '删除失败')
  }
}

onMounted(loadUsers)
</script>

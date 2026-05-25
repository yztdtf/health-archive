<template>
  <div>
    <h2 style="margin-top:0;color:#303133">个人中心</h2>

    <el-card shadow="never" style="max-width:600px" v-loading="loading">
      <el-form :model="form" label-width="100px">
        <el-form-item label="用户名">
          <el-input :value="userStore.userInfo?.username" disabled />
        </el-form-item>
        <el-form-item label="角色">
          <el-tag>{{ userStore.userInfo?.role === 'admin' ? '管理员' : '普通用户' }}</el-tag>
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="form.real_name" placeholder="请输入真实姓名" />
        </el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="form.gender">
            <el-radio value="male">男</el-radio>
            <el-radio value="female">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="出生日期">
          <el-date-picker v-model="form.birth_date" type="date" placeholder="选择日期" value-format="YYYY-MM-DD" style="width:100%" />
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.phone" placeholder="请输入手机号" />
        </el-form-item>
        <el-form-item label="身份证号">
          <el-input v-model="form.id_card" placeholder="请输入身份证号" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :loading="saving" @click="handleSave">保存修改</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../stores/user'
import { userApi } from '../api'

const userStore = useUserStore()
const loading = ref(false)
const saving = ref(false)
const form = reactive({
  real_name: '',
  gender: 'male',
  birth_date: null,
  phone: '',
  id_card: '',
})

onMounted(async () => {
  loading.value = true
  await userStore.fetchProfile()
  const u = userStore.userInfo
  if (u) {
    form.real_name = u.real_name || ''
    form.gender = u.gender || 'male'
    form.birth_date = u.birth_date || null
    form.phone = u.phone || ''
    form.id_card = u.id_card || ''
  }
  loading.value = false
})

async function handleSave() {
  saving.value = true
  try {
    await userApi.updateProfile(form)
    await userStore.fetchProfile()
    ElMessage.success('保存成功')
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '保存失败')
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <div>
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
      <h2 style="margin:0;color:#303133">机构管理</h2>
      <el-button type="primary" @click="openDialog()">
        <el-icon><Plus /></el-icon> 新增机构
      </el-button>
    </div>

    <el-card shadow="never">
      <el-table :data="institutions" style="width:100%" v-loading="loading" stripe border>
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column prop="name" label="机构名称" show-overflow-tooltip />
        <el-table-column prop="address" label="地址" show-overflow-tooltip />
        <el-table-column prop="phone" label="电话" width="130" />
        <el-table-column prop="district" label="区域" width="100" />
        <el-table-column prop="type" label="类型" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.type === 'public' ? 'success' : 'warning'" size="small">
              {{ row.type === 'public' ? '公立' : '私立' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="140" align="center">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="openDialog(row)">编辑</el-button>
            <el-popconfirm title="确定删除？" @confirm="handleDelete(row.id)">
              <template #reference>
                <el-button type="danger" link size="small">删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="editId ? '编辑机构' : '新增机构'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称" required>
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="地址">
          <el-input v-model="form.address" />
        </el-form-item>
        <el-form-item label="电话">
          <el-input v-model="form.phone" />
        </el-form-item>
        <el-form-item label="区域">
          <el-input v-model="form.district" />
        </el-form-item>
        <el-form-item label="类型">
          <el-radio-group v-model="form.type">
            <el-radio value="public">公立</el-radio>
            <el-radio value="private">私立</el-radio>
          </el-radio-group>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="saving" @click="handleSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import { adminApi } from '../../api'

const loading = ref(false)
const saving = ref(false)
const dialogVisible = ref(false)
const institutions = ref([])
const editId = ref(null)
const form = reactive({ name: '', address: '', phone: '', district: '', type: 'public' })

async function loadData() {
  loading.value = true
  try {
    const res = await adminApi.listInstitutions()
    institutions.value = res.data
  } catch {}
  loading.value = false
}

function openDialog(row) {
  if (row) {
    editId.value = row.id
    Object.assign(form, { name: row.name, address: row.address || '', phone: row.phone || '', district: row.district || '', type: row.type })
  } else {
    editId.value = null
    Object.assign(form, { name: '', address: '', phone: '', district: '', type: 'public' })
  }
  dialogVisible.value = true
}

async function handleSave() {
  if (!form.name) { ElMessage.warning('请输入机构名称'); return }
  saving.value = true
  try {
    if (editId.value) {
      await adminApi.updateInstitution(editId.value, form)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createInstitution(form)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadData()
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '操作失败')
  } finally {
    saving.value = false
  }
}

async function handleDelete(id) {
  try {
    await adminApi.deleteInstitution(id)
    ElMessage.success('已删除')
    loadData()
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '删除失败')
  }
}

onMounted(loadData)
</script>

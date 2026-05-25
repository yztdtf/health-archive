<template>
  <div>
    <h2 style="margin-top:0;color:#303133">亲属管理</h2>

    <el-row :gutter="20">
      <el-col :span="14">
        <el-card shadow="never">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">我的亲属</span>
              <el-button type="primary" size="small" @click="showAddDialog = true">绑定亲属</el-button>
            </div>
          </template>

          <el-table :data="relations" style="width:100%" empty-text="暂无绑定的亲属" v-loading="loading">
            <el-table-column label="亲属" width="120">
              <template #default="{ row }">
                {{ row.user_id === currentUserId ? row.relative_name : row.user_name }}
              </template>
            </el-table-column>
            <el-table-column prop="relation_type" label="关系" width="100" />
            <el-table-column label="状态" width="100" align="center">
              <template #default="{ row }">
                <el-tag :type="statusType(row.status)" size="small">{{ statusText(row.status) }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column label="操作" align="center">
              <template #default="{ row }">
                <el-button
                  v-if="row.status === 'accepted'"
                  type="primary" link size="small"
                  @click="viewFamilyReports(row)"
                >查看报告</el-button>
                <el-popconfirm title="确定解除绑定？" @confirm="handleDelete(row.id)">
                  <template #reference>
                    <el-button type="danger" link size="small">解除</el-button>
                  </template>
                </el-popconfirm>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>

      <el-col :span="10">
        <el-card shadow="never">
          <template #header><span style="font-weight:600">待处理的绑定请求</span></template>

          <div v-if="pendingList.length === 0" style="text-align:center;color:#909399;padding:20px">暂无待处理请求</div>
          <div v-for="item in pendingList" :key="item.id" style="display:flex;align-items:center;justify-content:space-between;padding:12px 0;border-bottom:1px solid #ebeef5">
            <div>
              <div style="font-weight:600">{{ item.user_name }}</div>
              <div style="font-size:12px;color:#909399">请求绑定为：{{ item.relation_type }}</div>
            </div>
            <div style="display:flex;gap:8px">
              <el-button type="success" size="small" @click="handleAccept(item.id)">接受</el-button>
              <el-button type="danger" size="small" plain @click="handleReject(item.id)">拒绝</el-button>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="showAddDialog" title="绑定亲属" width="420px">
      <el-form :model="addForm" label-width="100px">
        <el-form-item label="亲属用户名">
          <el-input v-model="addForm.relative_username" placeholder="请输入对方的用户名" />
        </el-form-item>
        <el-form-item label="关系">
          <el-select v-model="addForm.relation_type" placeholder="请选择关系" style="width:100%">
            <el-option label="父母" value="父母" />
            <el-option label="子女" value="子女" />
            <el-option label="配偶" value="配偶" />
            <el-option label="兄弟姐妹" value="兄弟姐妹" />
            <el-option label="其他" value="其他" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" :loading="addLoading" @click="handleAdd">发送请求</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { familyApi } from '../api'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const addLoading = ref(false)
const showAddDialog = ref(false)
const relations = ref([])
const pendingList = ref([])
const addForm = reactive({ relative_username: '', relation_type: '' })

const currentUserId = computed(() => userStore.userInfo?.id)

const statusType = (s) => ({ pending: 'warning', accepted: 'success', rejected: 'danger' }[s] || 'info')
const statusText = (s) => ({ pending: '待确认', accepted: '已绑定', rejected: '已拒绝' }[s] || s)

function viewFamilyReports(row) {
  const targetId = row.user_id === currentUserId.value ? row.relative_id : row.user_id
  router.push(`/reports?user_id=${targetId}`)
}

async function loadData() {
  loading.value = true
  try {
    const [relRes, pendRes] = await Promise.all([familyApi.list(), familyApi.pending()])
    relations.value = relRes.data
    pendingList.value = pendRes.data
  } catch {}
  loading.value = false
}

async function handleAdd() {
  if (!addForm.relative_username || !addForm.relation_type) {
    ElMessage.warning('请填写完整信息')
    return
  }
  addLoading.value = true
  try {
    await familyApi.create(addForm)
    ElMessage.success('绑定请求已发送')
    showAddDialog.value = false
    addForm.relative_username = ''
    addForm.relation_type = ''
    loadData()
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '操作失败')
  } finally {
    addLoading.value = false
  }
}

async function handleAccept(id) {
  await familyApi.accept(id)
  ElMessage.success('已接受')
  loadData()
}

async function handleReject(id) {
  await familyApi.reject(id)
  ElMessage.success('已拒绝')
  loadData()
}

async function handleDelete(id) {
  await familyApi.delete(id)
  ElMessage.success('已解除')
  loadData()
}

onMounted(() => {
  userStore.fetchProfile()
  loadData()
})
</script>

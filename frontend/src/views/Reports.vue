<template>
  <div>
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
      <h2 style="margin:0;color:#303133">体检报告列表</h2>
      <el-button type="primary" @click="$router.push('/add-report')">
        <el-icon><Plus /></el-icon> 录入新报告
      </el-button>
    </div>

    <el-card shadow="never">
      <el-table :data="reports" style="width:100%" v-loading="loading" empty-text="暂无体检报告" stripe>
        <el-table-column prop="checkup_date" label="体检日期" width="130" sortable />
        <el-table-column prop="institution_name" label="体检机构" show-overflow-tooltip>
          <template #default="{ row }">{{ row.institution_name || '未指定' }}</template>
        </el-table-column>
        <el-table-column prop="package_name" label="套餐类型" width="130">
          <template #default="{ row }">{{ row.package_name || '-' }}</template>
        </el-table-column>
        <el-table-column prop="result_count" label="检查项数" width="100" align="center" />
        <el-table-column label="异常项数" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="row.abnormal_count > 0 ? 'danger' : 'success'" size="small">
              {{ row.abnormal_count }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="160" align="center">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="$router.push(`/reports/${row.id}`)">详情</el-button>
            <el-popconfirm title="确定删除该报告？" @confirm="handleDelete(row.id)">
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
import { Plus } from '@element-plus/icons-vue'
import { reportApi } from '../api'

const loading = ref(false)
const reports = ref([])

async function loadReports() {
  loading.value = true
  try {
    const res = await reportApi.list()
    reports.value = res.data
  } catch {}
  loading.value = false
}

async function handleDelete(id) {
  try {
    await reportApi.delete(id)
    ElMessage.success('删除成功')
    loadReports()
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '删除失败')
  }
}

onMounted(loadReports)
</script>

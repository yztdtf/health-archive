<template>
  <div>
    <h2 style="margin-top:0;color:#303133">首页概览</h2>

    <el-row :gutter="20" style="margin-bottom:24px">
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top:3px solid #409eff">
          <div class="stat-icon" style="background:#ecf5ff"><el-icon :size="28" color="#409eff"><Document /></el-icon></div>
          <div class="stat-info"><div class="stat-num">{{ stats.reportCount }}</div><div class="stat-label">体检报告</div></div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top:3px solid #67c23a">
          <div class="stat-icon" style="background:#f0f9eb"><el-icon :size="28" color="#67c23a"><Calendar /></el-icon></div>
          <div class="stat-info"><div class="stat-num">{{ stats.latestDate || '无' }}</div><div class="stat-label">最近体检</div></div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top:3px solid #e6a23c">
          <div class="stat-icon" style="background:#fdf6ec"><el-icon :size="28" color="#e6a23c"><Warning /></el-icon></div>
          <div class="stat-info"><div class="stat-num">{{ stats.abnormalCount }}</div><div class="stat-label">异常指标</div></div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top:3px solid #909399">
          <div class="stat-icon" style="background:#f4f4f5"><el-icon :size="28" color="#909399"><UserFilled /></el-icon></div>
          <div class="stat-info"><div class="stat-num">{{ stats.familyCount }}</div><div class="stat-label">绑定亲属</div></div>
        </el-card>
      </el-col>
    </el-row>

    <el-card shadow="never">
      <template #header>
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span style="font-weight:600">最近体检报告</span>
          <el-button type="primary" size="small" @click="$router.push('/add-report')">录入新报告</el-button>
        </div>
      </template>
      <el-table :data="recentReports" style="width:100%" v-loading="loading" empty-text="暂无体检报告">
        <el-table-column prop="checkup_date" label="体检日期" width="130" />
        <el-table-column prop="institution_name" label="体检机构" show-overflow-tooltip />
        <el-table-column prop="package_name" label="套餐" width="120" />
        <el-table-column prop="result_count" label="检查项目" width="100" align="center" />
        <el-table-column prop="abnormal_count" label="异常项" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.abnormal_count > 0 ? 'danger' : 'success'" size="small">{{ row.abnormal_count }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="100" align="center">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="$router.push(`/reports/${row.id}`)">查看</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { reportApi, familyApi } from '../api'
import { Document, Calendar, Warning, UserFilled } from '@element-plus/icons-vue'

const loading = ref(false)
const recentReports = ref([])
const stats = ref({ reportCount: 0, latestDate: '', abnormalCount: 0, familyCount: 0 })

onMounted(async () => {
  loading.value = true
  try {
    const [reportRes, familyRes] = await Promise.all([reportApi.list(), familyApi.list()])
    const reports = reportRes.data
    recentReports.value = reports.slice(0, 5)
    stats.value.reportCount = reports.length
    stats.value.latestDate = reports.length > 0 ? reports[0].checkup_date : ''
    stats.value.abnormalCount = reports.reduce((sum, r) => sum + r.abnormal_count, 0)
    stats.value.familyCount = familyRes.data.filter(f => f.status === 'accepted').length
  } catch {}
  loading.value = false
})
</script>

<style scoped>
.stat-card {
  display: flex;
  align-items: center;
}
.stat-card :deep(.el-card__body) {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 20px;
  width: 100%;
}
.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.stat-num {
  font-size: 24px;
  font-weight: 700;
  color: #303133;
}
.stat-label {
  font-size: 13px;
  color: #909399;
  margin-top: 2px;
}
</style>

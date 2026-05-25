<template>
  <div v-loading="loading">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:16px">
      <el-button @click="$router.back()" :icon="ArrowLeft" circle />
      <h2 style="margin:0;color:#303133">体检报告详情</h2>
    </div>

    <el-card shadow="never" style="margin-bottom:20px" v-if="report">
      <el-descriptions :column="3" border>
        <el-descriptions-item label="体检日期">{{ report.checkup_date }}</el-descriptions-item>
        <el-descriptions-item label="体检机构">{{ report.institution_name || '未指定' }}</el-descriptions-item>
        <el-descriptions-item label="套餐类型">{{ report.package_name || '-' }}</el-descriptions-item>
        <el-descriptions-item label="检查项数">{{ report.result_count }}</el-descriptions-item>
        <el-descriptions-item label="异常项数">
          <el-tag :type="report.abnormal_count > 0 ? 'danger' : 'success'">{{ report.abnormal_count }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="备注">{{ report.notes || '无' }}</el-descriptions-item>
      </el-descriptions>
    </el-card>

    <el-card shadow="never" v-if="report">
      <template #header><span style="font-weight:600">检查结果</span></template>
      <div v-for="(items, category) in groupedResults" :key="category" style="margin-bottom:20px">
        <h4 style="color:#409eff;margin:0 0 8px;border-left:3px solid #409eff;padding-left:8px">{{ category }}</h4>
        <el-table :data="items" size="small" stripe border>
          <el-table-column prop="item_name" label="项目名称" width="220" />
          <el-table-column label="检测值" width="120" align="center">
            <template #default="{ row }">
              <span :style="{ color: row.is_abnormal ? '#f56c6c' : '#303133', fontWeight: row.is_abnormal ? 'bold' : 'normal' }">
                {{ row.value_numeric !== null ? row.value_numeric : row.value_text }}
              </span>
              <span v-if="row.is_abnormal" style="margin-left:4px">
                <el-icon color="#f56c6c" :size="14"><WarningFilled /></el-icon>
              </span>
            </template>
          </el-table-column>
          <el-table-column prop="unit" label="单位" width="100" align="center">
            <template #default="{ row }">{{ row.unit || '-' }}</template>
          </el-table-column>
          <el-table-column label="参考范围" width="150" align="center">
            <template #default="{ row }">
              <template v-if="row.reference_low !== null && row.reference_high !== null">
                {{ row.reference_low }} - {{ row.reference_high }}
              </template>
              <template v-else>-</template>
            </template>
          </el-table-column>
          <el-table-column label="状态" width="80" align="center">
            <template #default="{ row }">
              <el-tag :type="row.is_abnormal ? 'danger' : 'success'" size="small">
                {{ row.is_abnormal ? '异常' : '正常' }}
              </el-tag>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { reportApi } from '../api'
import { ArrowLeft, WarningFilled } from '@element-plus/icons-vue'

const route = useRoute()
const loading = ref(false)
const report = ref(null)

const groupedResults = computed(() => {
  if (!report.value) return {}
  const groups = {}
  for (const r of report.value.results) {
    const cat = r.category_name || '其他'
    if (!groups[cat]) groups[cat] = []
    groups[cat].push(r)
  }
  return groups
})

onMounted(async () => {
  loading.value = true
  try {
    const res = await reportApi.detail(route.params.id)
    report.value = res.data
  } catch {}
  loading.value = false
})
</script>

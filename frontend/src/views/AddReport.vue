<template>
  <div>
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:16px">
      <el-button @click="$router.back()" :icon="ArrowLeft" circle />
      <h2 style="margin:0;color:#303133">录入体检报告</h2>
    </div>

    <el-card shadow="never" style="margin-bottom:20px">
      <template #header><span style="font-weight:600">基本信息</span></template>
      <el-form :model="form" label-width="100px" style="max-width:600px">
        <el-form-item label="体检日期" required>
          <el-date-picker v-model="form.checkup_date" type="date" placeholder="选择日期" value-format="YYYY-MM-DD" style="width:100%" />
        </el-form-item>
        <el-form-item label="体检机构">
          <el-select v-model="form.institution_id" placeholder="选择体检机构" clearable style="width:100%">
            <el-option v-for="inst in institutions" :key="inst.id" :label="inst.name" :value="inst.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="套餐类型">
          <el-select v-model="form.package_name" placeholder="选择套餐" clearable style="width:100%">
            <el-option label="A套餐-综合套餐" value="A套餐-综合套餐" />
            <el-option label="B套餐-心脑血管" value="B套餐-心脑血管" />
            <el-option label="C套餐-内分泌" value="C套餐-内分泌" />
            <el-option label="D套餐-消化及呼吸" value="D套餐-消化及呼吸" />
            <el-option label="E套餐-女性" value="E套餐-女性" />
          </el-select>
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="form.notes" type="textarea" :rows="2" placeholder="可选填写备注" />
        </el-form-item>
      </el-form>
    </el-card>

    <el-card shadow="never" v-for="cat in categories" :key="cat.id" style="margin-bottom:16px">
      <template #header>
        <span style="font-weight:600;color:#409eff">{{ cat.name }}</span>
        <span style="color:#909399;font-size:12px;margin-left:8px">（仅填写已检测的项目）</span>
      </template>
      <el-form label-width="200px">
        <el-form-item v-for="item in cat.items" :key="item.id" :label="item.name">
          <div style="display:flex;align-items:center;gap:8px;width:100%">
            <el-input-number
              v-if="item.item_type === 'quantitative'"
              v-model="itemValues[item.id]"
              :controls="false"
              :precision="2"
              placeholder="请输入数值"
              style="width:160px"
            />
            <el-input
              v-else
              v-model="itemTexts[item.id]"
              placeholder="如：阴性/阳性"
              style="width:160px"
            />
            <span v-if="item.unit" style="color:#909399;font-size:13px">{{ item.unit }}</span>
            <span v-if="item.reference_low !== null" style="color:#c0c4cc;font-size:12px">
              (参考: {{ item.reference_low }} - {{ item.reference_high }})
            </span>
          </div>
        </el-form-item>
      </el-form>
    </el-card>

    <div style="text-align:center;padding:20px 0">
      <el-button type="primary" size="large" :loading="submitting" @click="handleSubmit" style="width:200px">
        提交报告
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { ArrowLeft } from '@element-plus/icons-vue'
import { reportApi, vizApi, institutionApi } from '../api'

const router = useRouter()
const submitting = ref(false)
const institutions = ref([])
const categories = ref([])
const itemValues = reactive({})
const itemTexts = reactive({})
const form = reactive({
  checkup_date: '',
  institution_id: null,
  package_name: '',
  notes: '',
})

onMounted(async () => {
  try {
    const [catRes, itemRes] = await Promise.all([
      vizApi.categories(),
      vizApi.items(),
    ])
    const cats = catRes.data.map(c => ({ ...c, items: [] }))
    const catMap = {}
    cats.forEach(c => { catMap[c.id] = c })
    itemRes.data.forEach(item => {
      if (catMap[item.category_id]) {
        catMap[item.category_id].items.push(item)
      }
    })
    categories.value = cats.filter(c => c.items.length > 0)
  } catch {}

  try {
    const res = await institutionApi.list()
    institutions.value = res.data
  } catch {
    institutions.value = []
  }
})

async function handleSubmit() {
  if (!form.checkup_date) {
    ElMessage.warning('请选择体检日期')
    return
  }

  const results = []
  for (const [itemId, value] of Object.entries(itemValues)) {
    if (value !== null && value !== undefined && value !== '') {
      results.push({ item_id: parseInt(itemId), value_numeric: value })
    }
  }
  for (const [itemId, value] of Object.entries(itemTexts)) {
    if (value) {
      results.push({ item_id: parseInt(itemId), value_text: value })
    }
  }

  if (results.length === 0) {
    ElMessage.warning('请至少填写一项检查结果')
    return
  }

  submitting.value = true
  try {
    await reportApi.create({ ...form, results })
    ElMessage.success('报告录入成功')
    router.push('/reports')
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>

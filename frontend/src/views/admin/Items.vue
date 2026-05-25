<template>
  <div>
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
      <h2 style="margin:0;color:#303133">体检项目管理</h2>
      <el-button type="primary" @click="openDialog()">
        <el-icon><Plus /></el-icon> 新增项目
      </el-button>
    </div>

    <el-card shadow="never">
      <div style="margin-bottom:16px">
        <el-select v-model="filterCategory" placeholder="筛选分类" clearable @change="loadData" style="width:200px">
          <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
        </el-select>
      </div>

      <el-table :data="items" style="width:100%" v-loading="loading" stripe border>
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="category_name" label="分类" width="120" />
        <el-table-column prop="name" label="项目名称" show-overflow-tooltip />
        <el-table-column prop="unit" label="单位" width="90" align="center">
          <template #default="{ row }">{{ row.unit || '-' }}</template>
        </el-table-column>
        <el-table-column label="参考范围" width="150" align="center">
          <template #default="{ row }">
            <template v-if="row.reference_low !== null">{{ row.reference_low }} - {{ row.reference_high }}</template>
            <template v-else>-</template>
          </template>
        </el-table-column>
        <el-table-column prop="item_type" label="类型" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.item_type === 'quantitative' ? '' : 'info'" size="small">
              {{ row.item_type === 'quantitative' ? '定量' : '定性' }}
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

    <el-dialog v-model="dialogVisible" :title="editId ? '编辑项目' : '新增项目'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="分类" required>
          <el-select v-model="form.category_id" placeholder="选择分类" style="width:100%">
            <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="名称" required>
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="单位">
          <el-input v-model="form.unit" placeholder="如 mmol/L" />
        </el-form-item>
        <el-form-item label="参考下限">
          <el-input-number v-model="form.reference_low" :controls="false" :precision="2" style="width:100%" />
        </el-form-item>
        <el-form-item label="参考上限">
          <el-input-number v-model="form.reference_high" :controls="false" :precision="2" style="width:100%" />
        </el-form-item>
        <el-form-item label="类型">
          <el-radio-group v-model="form.item_type">
            <el-radio value="quantitative">定量</el-radio>
            <el-radio value="qualitative">定性</el-radio>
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
const items = ref([])
const categories = ref([])
const filterCategory = ref(null)
const editId = ref(null)
const form = reactive({
  category_id: null, name: '', unit: '',
  reference_low: null, reference_high: null, item_type: 'quantitative',
})

async function loadData() {
  loading.value = true
  try {
    const res = await adminApi.listItems(filterCategory.value || undefined)
    items.value = res.data
  } catch {}
  loading.value = false
}

async function loadCategories() {
  try {
    const res = await adminApi.listCategories()
    categories.value = res.data
  } catch {}
}

function openDialog(row) {
  if (row) {
    editId.value = row.id
    Object.assign(form, {
      category_id: row.category_id, name: row.name, unit: row.unit || '',
      reference_low: row.reference_low, reference_high: row.reference_high,
      item_type: row.item_type,
    })
  } else {
    editId.value = null
    Object.assign(form, {
      category_id: null, name: '', unit: '',
      reference_low: null, reference_high: null, item_type: 'quantitative',
    })
  }
  dialogVisible.value = true
}

async function handleSave() {
  if (!form.category_id || !form.name) { ElMessage.warning('请填写必填项'); return }
  saving.value = true
  try {
    if (editId.value) {
      await adminApi.updateItem(editId.value, form)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createItem(form)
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
    await adminApi.deleteItem(id)
    ElMessage.success('已删除')
    loadData()
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '删除失败')
  }
}

onMounted(() => {
  loadCategories()
  loadData()
})
</script>

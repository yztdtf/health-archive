<template>
  <div>
    <h2 style="margin-top:0;color:#303133">数据可视化</h2>

    <el-card shadow="never" style="margin-bottom:20px">
      <el-form :inline="true">
        <el-form-item label="检查分类">
          <el-select v-model="selectedCategory" placeholder="全部分类" clearable @change="loadItems" style="width:180px">
            <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="检查项目">
          <el-select v-model="selectedItem" placeholder="请选择项目" @change="loadTrend" style="width:260px">
            <el-option v-for="item in items" :key="item.id" :label="`${item.name} (${item.unit || ''})`" :value="item.id" />
          </el-select>
        </el-form-item>
      </el-form>
    </el-card>

    <el-row :gutter="20" v-if="trendData">
      <el-col :span="12">
        <el-card shadow="never">
          <template #header><span style="font-weight:600">折线趋势图</span></template>
          <div ref="lineChartRef" style="height:400px"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="never">
          <template #header><span style="font-weight:600">柱状对比图</span></template>
          <div ref="barChartRef" style="height:400px"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-empty v-else-if="selectedItem && !loading" description="暂无该项目的历史数据" />
    <el-empty v-else-if="!selectedItem" description="请选择一个检查项目查看趋势" />
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick, onUnmounted } from 'vue'
import * as echarts from 'echarts'
import { vizApi } from '../api'

const categories = ref([])
const items = ref([])
const selectedCategory = ref(null)
const selectedItem = ref(null)
const trendData = ref(null)
const loading = ref(false)
const lineChartRef = ref(null)
const barChartRef = ref(null)
let lineChart = null
let barChart = null

onMounted(async () => {
  const res = await vizApi.categories()
  categories.value = res.data
  await loadItems()
})

onUnmounted(() => {
  lineChart?.dispose()
  barChart?.dispose()
})

async function loadItems() {
  const res = await vizApi.items(selectedCategory.value)
  items.value = res.data
  selectedItem.value = null
  trendData.value = null
}

async function loadTrend() {
  if (!selectedItem.value) return
  loading.value = true
  try {
    const res = await vizApi.trend(selectedItem.value)
    if (res.data.dates.length === 0) {
      trendData.value = null
      return
    }
    trendData.value = res.data
    await nextTick()
    renderCharts()
  } catch {}
  loading.value = false
}

function renderCharts() {
  const { dates, values, item_name, unit, reference_low, reference_high } = trendData.value

  lineChart?.dispose()
  barChart?.dispose()

  lineChart = echarts.init(lineChartRef.value)
  barChart = echarts.init(barChartRef.value)

  const markLines = []
  if (reference_low !== null) markLines.push({ yAxis: reference_low, name: '参考下限', lineStyle: { color: '#e6a23c', type: 'dashed' } })
  if (reference_high !== null) markLines.push({ yAxis: reference_high, name: '参考上限', lineStyle: { color: '#f56c6c', type: 'dashed' } })

  const lineOption = {
    title: { text: `${item_name} 变化趋势`, left: 'center', textStyle: { fontSize: 14 } },
    tooltip: { trigger: 'axis', formatter: (p) => `${p[0].axisValue}<br/>${p[0].seriesName}: ${p[0].value} ${unit || ''}` },
    xAxis: { type: 'category', data: dates, axisLabel: { rotate: 30 } },
    yAxis: { type: 'value', name: unit || '' },
    grid: { left: 60, right: 30, bottom: 60, top: 50 },
    series: [{
      name: item_name,
      type: 'line',
      data: values,
      smooth: true,
      symbol: 'circle',
      symbolSize: 8,
      lineStyle: { width: 3, color: '#409eff' },
      itemStyle: { color: '#409eff' },
      areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
        { offset: 0, color: 'rgba(64,158,255,0.3)' },
        { offset: 1, color: 'rgba(64,158,255,0.05)' },
      ])},
      markLine: markLines.length ? { data: markLines, silent: true, label: { position: 'insideEndTop' } } : undefined,
    }],
  }

  const barColors = values.map(v => {
    if (reference_low !== null && v < reference_low) return '#e6a23c'
    if (reference_high !== null && v > reference_high) return '#f56c6c'
    return '#67c23a'
  })

  const barOption = {
    title: { text: `${item_name} 历次对比`, left: 'center', textStyle: { fontSize: 14 } },
    tooltip: { trigger: 'axis', formatter: (p) => `${p[0].axisValue}<br/>${p[0].seriesName}: ${p[0].value} ${unit || ''}` },
    xAxis: { type: 'category', data: dates, axisLabel: { rotate: 30 } },
    yAxis: { type: 'value', name: unit || '' },
    grid: { left: 60, right: 30, bottom: 60, top: 50 },
    series: [{
      name: item_name,
      type: 'bar',
      data: values.map((v, i) => ({ value: v, itemStyle: { color: barColors[i] } })),
      barMaxWidth: 40,
      markLine: markLines.length ? { data: markLines, silent: true, label: { position: 'insideEndTop' } } : undefined,
    }],
  }

  lineChart.setOption(lineOption)
  barChart.setOption(barOption)

  window.addEventListener('resize', () => {
    lineChart?.resize()
    barChart?.resize()
  })
}
</script>

<template>
  <el-container style="min-height:100vh">
    <el-aside :width="isCollapsed ? '64px' : '220px'" style="background:#304156;transition:width 0.3s">
      <div class="logo" :class="{ collapsed: isCollapsed }">
        <el-icon :size="24" color="#409eff"><FirstAidKit /></el-icon>
        <span v-show="!isCollapsed">健康档案</span>
      </div>
      <el-menu
        :default-active="route.path"
        :collapse="isCollapsed"
        :router="true"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409eff"
        :collapse-transition="false"
      >
        <el-menu-item index="/home">
          <el-icon><HomeFilled /></el-icon>
          <template #title>首页</template>
        </el-menu-item>
        <el-menu-item index="/reports">
          <el-icon><Document /></el-icon>
          <template #title>体检报告</template>
        </el-menu-item>
        <el-menu-item index="/add-report">
          <el-icon><Plus /></el-icon>
          <template #title>录入报告</template>
        </el-menu-item>
        <el-menu-item index="/visualization">
          <el-icon><TrendCharts /></el-icon>
          <template #title>数据可视化</template>
        </el-menu-item>
        <el-menu-item index="/family">
          <el-icon><UserFilled /></el-icon>
          <template #title>亲属管理</template>
        </el-menu-item>
        <el-menu-item index="/profile">
          <el-icon><Setting /></el-icon>
          <template #title>个人中心</template>
        </el-menu-item>

        <template v-if="userStore.role === 'admin'">
          <el-divider style="border-color:#4a5568;margin:12px 0" />
          <el-menu-item index="/admin/users">
            <el-icon><User /></el-icon>
            <template #title>用户管理</template>
          </el-menu-item>
          <el-menu-item index="/admin/institutions">
            <el-icon><OfficeBuilding /></el-icon>
            <template #title>机构管理</template>
          </el-menu-item>
          <el-menu-item index="/admin/items">
            <el-icon><List /></el-icon>
            <template #title>项目管理</template>
          </el-menu-item>
        </template>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header style="display:flex;align-items:center;justify-content:space-between;background:#fff;box-shadow:0 1px 4px rgba(0,21,41,0.08)">
        <el-icon :size="20" style="cursor:pointer" @click="isCollapsed = !isCollapsed"><Fold v-if="!isCollapsed" /><Expand v-else /></el-icon>
        <div style="display:flex;align-items:center;gap:16px">
          <el-badge :value="pendingCount" :hidden="pendingCount === 0" type="danger">
            <el-icon :size="18" style="cursor:pointer" @click="$router.push('/family')"><Bell /></el-icon>
          </el-badge>
          <el-dropdown @command="handleCommand">
            <span style="cursor:pointer;display:flex;align-items:center;gap:8px;color:#606266">
              <el-avatar :size="32" style="background:#409eff">{{ avatarText }}</el-avatar>
              {{ displayName }}
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <el-main style="background:#f0f2f5;padding:20px">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'
import { familyApi } from '../api'
import {
  HomeFilled, Document, Plus, TrendCharts, UserFilled, Setting,
  User, OfficeBuilding, List, Fold, Expand, Bell, FirstAidKit,
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const isCollapsed = ref(false)
const pendingCount = ref(0)

const displayName = computed(() => userStore.userInfo?.real_name || userStore.userInfo?.username || '用户')
const avatarText = computed(() => (displayName.value || '用')[0])

onMounted(async () => {
  await userStore.fetchProfile()
  try {
    const res = await familyApi.pending()
    pendingCount.value = res.data.length
  } catch {}
})

function handleCommand(cmd) {
  if (cmd === 'profile') router.push('/profile')
  else if (cmd === 'logout') {
    userStore.logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: #fff;
  font-size: 18px;
  font-weight: bold;
  white-space: nowrap;
  overflow: hidden;
}
.logo.collapsed span { display: none; }
.el-menu { border-right: none; }
</style>

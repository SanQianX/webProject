<template>
  <div class="bg-gray-50 min-h-screen flex flex-col">
    <!-- 顶部导航栏 -->
    <header class="bg-white border-b border-gray-200 py-3 px-4 shadow-sm">
      <div class="max-w-6xl mx-auto flex justify-between items-center">
        <h1 class="text-xl font-bold text-gray-800">服务中心</h1>
        <div class="flex items-center gap-3">
          <!-- 动态显示用户名：加载中显示“加载中...”，失败显示“用户” -->
          <span class="text-gray-600" v-if="loading">加载中...</span>
          <span class="text-gray-600" v-else>{{ userName || '用户' }}</span>
          <div class="w-8 h-8 rounded-full-fullbg-primary/10 text-primary flex items-center justify-center">
            <i class="fa fa-user"></i>
          </div>
        </div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="flex-1 px-4 py-6">
      <div class="max-w-6xl mx-auto">
        <p class="text-gray-600 mb-6">为您提供专业的数据恢复服务，安全高效</p>
        
        <!-- 主要服务：左右布局 -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
          <!-- 聊天记录恢复 -->
          <div class="bg-white rounded-xl p-5 border border-gray-100 card-shadowcard-hover">
            <div class="flex justify-between items-start mb-3">
              <h2 class="text-lg font-semibold text-primary">聊天记录恢复</h2>
            </div>
            <p class="text-gray-600 text-sm mb-4">
              深度扫描设备，快速恢复微信/QQ/短信聊天记录，支持文字、图片、文件，全程加密加密保障信息安全
            </p>
            <button 
              class="w-full py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors text-sm font-medium"
              @click="handleOrder('聊天记录恢复')"
            >
              详细信息
            </button>
          </div>

          <!-- 图片恢复 -->
          <div class="bg-white rounded-xl p-5 border border-gray-100 card-shadow card-hover">
            <div class="flex justify-between items-start mb-3">
              <h2 class="text-lg font-semibold text-secondary">图片/视频 恢复</h2>
            </div>
            <p class="text-gray-600 text-sm mb-4">
              支持设备本地、相册、云端误删图片恢复，保留原图高清质量，支持JPG/PNG/RAW等多种格式
            </p>
            <button 
              class="w-full py-2 bg-secondary text-white roundedrounded-lg hover:bg-secondary/90 transition-colors text-sm font-medium"
              @click="handleOrder('图片恢复')"
            >
              详细信息
            </button>
          </div>
        </div>

        <!-- 更多推荐服务 -->
        <div class="mb-6">
          <h3 class="text-gray-800 font-semibold mb-4">更多推荐服务</h3>
          <div class="grid grid-cols-3 gap-4">
            <!-- 硬盘恢复（修复颜色类名冗余） -->
            <div 
              class="bg-white rounded-lg p-4 border border-gray-100 card-shadow card-hover cursor-pointer"
              @click="goToService('hard-drive-recovery')"
            >
              <div class="text-success text-2xl mb-2">
                <i class="fa fa-film"></i>
              </div>
              <h4 class="text-success font-medium mb-2">硬盘恢复</h4>
              <p class="text-gray-500 text-sm mb-3">专业恢复各类硬盘文件</p>
              <span class="text-xs text-success flex items-center">
                了解更多 <i class="fa fa-angle-right ml-1"></i>
              </span>
            </div>
            
            <!-- 存储卡恢复（修复颜色类名冗余） -->
            <div 
              class="bg-white rounded-lg p-4 border border-gray-100 card-shadow card-hover cursor-pointer"
              @click="goToService('memory-card-recovery')"
            >
              <div class="text-warning text-2xl mb-2">
                <i class="fa fa-file-text-o"></i>
              </div>
              <h4 class="text-warning font-medium mb-2">存储卡恢复</h4>
              <p class="text-gray-500 text-sm mb-3">专业恢复恢复各类存储卡</p>
              <span class="text-xs text-warning flex items-center">
                了解更多 <i class="fa fa-angle-right ml-1"></i>
              </span>
            </div>
            
            <!-- 工程师指导（修复路由调用语法和样式冗余） -->
            <div 
              class="bg-white rounded-lg p-4 border border-gray-100 card-shadow card-hover cursor-pointer"
              @click="goToService('engineer-guidance')"
            >
              <div class="text-danger text-2xl mb-2">
                <i class="fa fa-lock"></i>
              </div>
              <h4 class="text-danger font-medium mb-2">工程师指导</h4>
              <p class="text-gray-500 text-sm mb-3">专业工程师1对1指导服务</p>
              <span class="text-xs text-danger flex items-center">
                了解更多 <i class="fa fa-angle-right ml-1"></i>
              </span>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- 底部导航 -->
    <footer class="bg-white border-t border-gray-200 py-2 mt-auto">
      <div class="flex justify-around">
        <!-- 首页按钮：绑定活跃状态 -->
        <button 
          class="flex flex-col items-center text-sm font-medium"
          :class="activeTab === 'home' ? 'text-primary' : 'text-gray-500 hover:text-primary transition-colors'"
          @click="setActive('home')"
        >
          <i class="fa fa-home text-lg mb-1"></i>
          <span>首页</span>
        </button>
        
        <!-- 客服按钮：绑定跳转事件 -->
        <button 
          class="flex flex-col items-center text-sm font-medium"
          :class="activeTab === 'service' ? 'text-primary' : 'text-gray-500 hover:text-primary transition-colors'"
          @click="goToChat()"
        >
          <i class="fa fa-comments text-lg mb-1"></i>
          <span>客服</span>
        </button>
        
        <!-- 我的按钮：跳转到「我的」页面 -->
        <button 
          class="flex flex-col items-center text-sm font-medium transition-colors"
          :class="activeTab === 'mine' ? 'text-primary' : 'text-gray-500 hover:text-primary'"
          @click="handleNav('mine')"
        >
          <i class="fa fa-user text-lg mb-1"></i>
          <span>我的</span>
        </button>
      </div>
    </footer>
  </div>
</template>

<script setup>
// 引入必要依赖
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

// 1. 初始化路由（确保路由实例实例正常）
const router = useRouter()

// 2. 导航活跃状态管理
const activeTab = ref('home') 
// 用户名状态：默认空，加载中状态标识
const userName = ref('')
const loading = ref(false)
// 从localStorage获取登录时存储的userId
const userId = localStorage.getItem('userId')

// 3. 页面挂载时恢复导航状态
onMounted(() => {
  const savedTab = localStorage.getItem('activeNavItem')
  if (savedTab) activeTab.value = savedTab
  if (userId) {
    fetchUserName()
  }
})

// 4. 统一导航处理函数（跳转+状态存储）
const handleNav = (tab) => {
  activeTab.value = tab
  localStorage.setItem('activeNavItem', tab)
  
  switch (tab) {
    case 'home':
      router.push('/user') 
      break
    case 'mine':
      router.push('/user-center') 
      break
  }
}

// 5. 获取用户名接口调用
const fetchUserName = async () => {
  try {
    loading.value = true
    const token = localStorage.getItem('token')
    const response = await fetch(`/api/users/${userId}/info`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      }
    })

    const data = await response.json()
    if (response.ok && data.code === 200) {
      userName.value = data.data.username
    } else {
      console.error('获取用户名失败：', data.message || '接口请求失败')
    }
  } catch (error) {
    console.error('获取用户名网络错误：', error)
  } finally {
    loading.value = false
  }
}

// 6. 设置导航活跃状态
const setActive = (tab) => {
  activeTab.value = tab
  localStorage.setItem('activeNavItem', tab)
}

// 7. 订单提交逻辑
const handleOrder = (serviceType) => {
  if (serviceType === '聊天记录恢复') {
    router.push('/order-chat')
  } else if (serviceType === '图片恢复') {
    router.push('/order-image')
  } else {
    console.log(`提交【${serviceType}】服务订单`)
  }
}

// 8. 客服页面跳转
const goToChat = () => {
  setActive('service')
  router.push({
    name: 'ChatPage',
    params: { serviceType: '人工客服咨询' }
  })
}

// 9. 修复核心：服务跳转函数（修正routerrouter语法错误）
const goToService = (serviceType) => {
  switch (serviceType) {
    case 'hard-drive-recovery':
      router.push('/hard-drive-recovery') // 正确路由调用
      break
    case 'memory-card-recovery':
      router.push('/memory-card-recovery')
      break
    case 'engineer-guidance':
      router.push('/engineer-contact') 
      break
    default:
      router.push('/services')
  }
}
</script>

<style scoped>
/* 引入外部资源（建议在main.js全局引入，避免组件内重复引入） */
@import url('https://cdn.jsdelivr.net/npm/font-awesome@4.7.0/css/font-awesome.min.css');
@import url('https://cdn.tailwindcss.com'); 

/* 卡片基础样式 */
.card-shadow {
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
}

.card-hover {
  transition: all 0.3s ease;
}

.card-hover:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
}

/* 滚动条美化 */
::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 3px;
}
::-webkit-scrollbar-thumb {
  background: #c1c1c1;
  border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover {
  background: #a8a8a8;
}

/* 颜色变量（统一管理） */
.text-primary { color: #2563eb; }
.text-secondary { color: #6366f1; } /* 补充secondary颜色定义 */
.text-success { color: #10b981; }
.text-warning { color: #f59e0b; }
.text-danger { color: #ef4444; }
</style>
    
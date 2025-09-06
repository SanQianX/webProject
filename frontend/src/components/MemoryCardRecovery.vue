<template>
  <div class="bg-gray-50 min-h-screen flex flex-col">
    <header class="bg-white border-b border-gray-200 py-3 px-4 shadow-sm">
      <div class="max-w-6xl mx-auto flex justify-between items-center">
        <button 
          class="text-gray-600 hover:text-primary transition-colors mr-2"
          @click="goBack"
        >
          <i class="fa fa-arrow-left"></i>
        </button>
        <h1 class="text-xl font-bold text-primary">存储卡恢复服务</h1>
        <div></div>
      </div>
    </header>
    <main class="flex-1 px-4 py-6">
      <div class="max-w-6xl mx-auto">
        <!-- 服务介绍 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <div class="flex flex-col md:flex:flex-row gap-6">
            <div class="md:w-1/3">
              <img 
                src="https://picsum.photos/seed/memorycard/400/300" 
                alt="存储卡恢复演示，展示SD卡、TF卡等设备与数据恢复流程" 
                class="w-full h-48 object-cover rounded-lg"
              >
            </div>
            <div class="md:w-2/3">
              <h2 class="text-xl font-bold text-primary mb-3">专业存储卡数据恢复服务</h2>
              <p class="text-gray-600 mb-4">
                针对SD卡、TF卡、CF卡、U盘、记忆棒等各类移动存储设备，解决误删、格式化、损坏、无法识别等问题，
                高效恢复照片、视频、文档等数据，支持相机、手机、行车记录仪等设备的存储卡恢复。
              </p>
              <div class="flex flex-wrap gap-2">
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">SD/TF卡恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">U盘恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">相机卡恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">损坏修复</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 服务选项 -->
        <div class="mb-6">
          <h3 class="text-gray-800 font-semibold mb-4">选择服务类型</h3>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <!-- 基础检测服务 -->
            <div class="bg-white rounded-lg p-5 border border-gray-100 card-shadow card-hover cursor-pointer" @click="selectService(1)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-search"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">基础检测服务</h4>
              <p class="text-gray-500 text-sm mb-3">检测存储卡卡故障类型，评估数据可恢复性，生成检测报告</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥69</span>
              </div>
            </div>
            
            <!-- 快速恢复服务 -->
            <div class="bg-white rounded-lg p-5 border border-gray-100 card-shadowcard-hover cursor-pointer" @click="selectService(2)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-bolt"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">快速恢复服务</h4>
              <p class="text-gray-500 text-sm mb-3">优先处理，4小时内完成恢复，支持紧急照片/视频提取</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥299</span>
              </div>
            </div>
            
            <!-- 深度恢复服务 -->
            <div class="bg-white rounded-lg p-5 border border-primary card-shadow card-hover cursor-pointer relative" @click="selectService(3)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-recycle"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">深度恢复服务</h4>
              <p class="text-gray-500 text-sm mb-3">深度扫描+数据修复，支持损坏卡、加密卡恢复，确保高回收率</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥349</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 服务优势 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <h3 class="text-gray-800 font-semibold mb-6">我们的服务优势</h3>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-th-large"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">全类型卡支持</h4>
                <p class="text-gray-500 text-sm">兼容SD/TF/CF/U盘/记忆棒等所有主流主流存储卡类型</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-clock-o"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">快速响应恢复</h4>
                <p class="text-gray-500 text-sm">普通恢复24小时内完成，加急服务最快4小时交付</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-image"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">多媒体优先恢复</h4>
                <p class="text-gray-500 text-sm">针对照片、视频等多媒体文件优化恢复算法，保障画质完整</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-shield"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">安全无二次损坏</h4>
                <p class="text-gray-500 text-sm">采用只读模式扫描，不修改原卡数据，避免二次损坏风险</p>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 客服咨询 -->
        <div class="bg-primary/5 rounded-xl p-5 border border-primary/10 mb-6">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h3 class="font-semibold text-gray-800 mb-1">需要专业帮助？</h3>
              <p class="text-gray-600 text-sm">如果您不清楚存储卡故障类型或需要技术指导，请联系客服团队</p>
            </div>
            <button 
              class="py-2 px-4 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors text-sm font-medium self-start"
              @click="goToChat"
            >
              联系客服
            </button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

// 初始化路由实例
const router = useRouter()

// 返回上一页（跳转至服务中心首页）
const goBack = () => {
  router.push('/user')
}

// 选择服务类型：跳转至支付页面（携带服务参数）
const selectService = (serviceType) => {
  // 服务类型映射（用于支付页面显示）
  const serviceMap = {
    1: { name: '基础检测服务', price: 69, desc: '检测存储卡故障类型，评估数据可恢复性' },
    2: { name: '快速恢复服务', price: 299, desc: '4小时内完成恢复，支持紧急照片/视频提取' },
    3: { name: '深度恢复服务', price: 349, desc: '深度扫描+数据修复，支持损坏卡、加密卡恢复' }
  }
  
  // 跳转至支付页面（携带服务类型和存储卡恢复标识）
  router.push({
    path: '/service-payment',
    query: {
      serviceType: serviceType,
      serviceName: serviceMap[serviceType].name,
      servicePrice: serviceMap[serviceType].price,
      businessType: 'memory-card-recovery' // 业务类型：存储卡恢复
    }
  })
}

// 跳转至客服页面（携带存储卡恢复咨询标识）
const goToChat = () => {
  router.push({
    name: 'ChatPage',
    params: {
      serviceType: '存储卡恢复咨询',
      businessScene: 'memory-card' // 用于客服识别业务场景
    }
  })
}
</script>

<style scoped>
.text-primary {
  color: #2563eb;
}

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
</style>
    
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
        <h1 class="text-xl font-bold text-primary">硬盘恢复服务</h1>
        <div></div>
      </div>
    </header>
    <main class="flex-1 px-4 py-6">
      <div class="max-w-6xl mx-auto">
        <!-- 服务介绍 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <div class="flex flex-col md:flex-row gap-6">
            <div class="md:w-1/3">
              <img 
                src="https://picsum.photos/seed/hdd/400/300" 
                alt="硬盘恢复演示，展示专业硬盘检测设备与数据恢复流程" 
                class="w-full h-48 object-cover rounded-lg"
              >
            </div>
            <div class="md:w-2/3">
              <h2 class="text-xl font-bold text-primary mb-3">专业硬盘数据恢复服务</h2>
              <p class="text-gray-600 mb-4">
                针对机械硬盘（HDD）、固态硬盘（SSD）、移动硬盘等各类存储设备，解决误删、格式化、分区丢失、硬件故障等问题，
                支持文档、照片、视频、数据库等文件恢复，全程加密处理，保障数据安全。
              </p>
              <div class="flex flex-wrap gap-2">
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">HDD恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">SSD恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">分区修复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">硬件故障处理</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 服务选项 -->
        <div class="mb-6">
          <h3 class="text-gray-800 font-semibold mb-4">选择服务类型</h3>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <!-- 硬盘检测诊断 -->
            <div class="bg-white rounded-lg p-5 border border-gray-100 card-shadow card-hover cursor-pointer" @click="selectService(1)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-stethoscope"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">硬盘检测诊断</h4>
              <p class="text-gray-500 text-sm mb-3">检测硬盘故障类型，评估数据可恢复性，出具诊断报告</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥89</span>
              </div>
            </div>
            
            <!-- 加急恢复服务 -->
            <div class="bg-white rounded-lg p-5 border border-gray-100 card-shadow card-hover cursor-pointer" @click="selectService(2)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-bolt"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">加急恢复服务</h4>
              <p class="text-gray-500 text-sm mb-3">优先处理，6小时内完成恢复，支持紧急数据提取</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥599</span>
              </div>
            </div>
            
            <!-- 完整恢复服务 -->
            <div class="bg-white rounded-lg p-5 border border-primary card-shadow card-hover cursor-pointer relative" @click="selectService(3)">
                
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-recycle"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">完整恢复服务</h4>
              <p class="text-gray-500 text-sm mb-3">全流程数据恢复，含检测、修复、验证，确保最大回收率</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥399</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 服务优势 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <h3 class="text-gray-800 font-semibold mb-6">我们的服务优势</h3>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-microchip"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">专业设备支持</h4>
                <p class="text-gray-500 text-sm">配备硬盘修复专用设备与无尘操作环境，避免二次损坏</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-clock-o"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">高效恢复周期</h4>
                <p class="text-gray-500 text-sm">普通故障24-48小时完成，加急服务最快6小时交付</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-lock"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">数据保密承诺</h4>
                <p class="text-gray-500 text-sm">签署保密协议，全程加密操作，确保数据不泄露</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-check-circle"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1"></h4>
                <p class="text-gray-500 text-sm"></p>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 客服咨询 -->
        <div class="bg-primary/5 rounded-xl p-5 border border-primary/10 mb-6">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h3 class="font-semibold text-gray-800 mb-1">需要专业帮助？</h3>
              <p class="text-gray-600 text-sm">如果您不清楚硬盘故障类型或需要技术指导，请联系客服团队</p>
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
    1: { name: '硬盘检测诊断', price: 89, desc: '检测硬盘故障类型，评估数据可恢复性' },
    2: { name: '加急恢复服务', price: 599, desc: '6小时内完成恢复，支持紧急数据提取' },
    3: { name: '完整恢复服务', price: 399, desc: '全流程数据恢复，含检测、修复、验证' }
  }
  
  // 跳转至支付页面（携带服务类型和硬盘恢复标识）
  router.push({
    path: '/service-payment',
    query: {
      serviceType: serviceType,
      serviceName: serviceMap[serviceType].name,
      servicePrice: serviceMap[serviceType].price,
      businessType: 'hard-drive-recovery' // 业务类型：硬盘恢复
    }
  })
}

// 跳转至客服页面（携带硬盘恢复咨询标识）
const goToChat = () => {
  router.push({
    name: 'ChatPage',
    params: {
      serviceType: '硬盘恢复咨询',
      businessScene: 'hard-drive' // 用于客服识别业务场景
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
    
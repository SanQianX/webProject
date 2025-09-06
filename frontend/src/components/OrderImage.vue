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
        <h1 class="text-xl font-bold text-primary">图片视频恢复</h1>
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
                src="https://picsum.photos/seed/photorecovery/400/300" 
                alt="图片视频恢复演示" 
                class="w-full h-48 object-cover rounded-lg"
              >
            </div>
            <div class="md:w-2/3">
              <h2 class="text-xl font-bold text-primary mb-3">专业图片视频恢复服务</h2>
              <p class="text-gray-600 mb-4">
                我们提供专业的图片和视频恢复解决方案，支持各种存储设备的媒体文件恢复，包括手机、相机、U盘、硬盘等。无论是误删、格式化还是设备损坏，我们都能帮您找回珍贵的照片和视频。
              </p>
              <div class="flex flex-wrap gap-2">
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">照片恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">视频修复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">SD卡恢复</span>
                <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">硬盘恢复</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 服务选项 -->
        <div class="mb-6">
          <h3 class="text-gray-800 font-semibold mb-4">选择服务类型</h3>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <!-- 普通检测 -->
            <div class="bg-white rounded-lg p-5 border border-gray-100 card-shadow card-hover cursor-pointer" @click="selectService(1)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-search"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">普通媒体检测</h4>
              <p class="text-gray-500 text-sm mb-3">基础媒体文件扫描与检测，判断可恢复性</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥69</span>
              </div>
            </div>
            
            <!-- 加急检测 -->
            <div class="bg-white rounded-lg p-5 border border-gray-100 card-shadow card-hover cursor-pointer" @click="selectService(2)">
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-bolt"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">加急媒体检测</h4>
              <p class="text-gray-500 text-sm mb-3">优先处理，1小时内出检测结果</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥129</span>
              </div>
            </div>
            
            <!-- 完整恢复 -->
            <div class="bg-white rounded-lg p-5 border border-primary card-shadow card-hover cursor-pointer relative" @click="selectService(3)">
              <div class="absolute -top-2 right-4 bg-primary text-white text-xs py-1 px-2 rounded-full">推荐</div>
              <div class="text-primary text-2xl mb-3">
                <i class="fa fa-recycle"></i>
              </div>
              <h4 class="font-medium text-gray-800 mb-2">完整恢复服务</h4>
              <p class="text-gray-500 text-sm mb-3">专业恢复处理，修复损坏文件，确保高质量恢复</p>
              <div class="mt-auto">
                <span class="text-lg font-bold text-primary">¥499</span>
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
                <i class="fa fa-clock-o"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">专业团队 7x24h响应</h4>
                <p class="text-gray-500 text-sm">全天候服务支持，节假日无休，快速响应您的需求</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-user"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">工程师1对1远程指导</h4>
                <p class="text-gray-500 text-sm">专业工程师提供一对一服务，全程指导操作流程</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-file-text-o"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">可信伙伴、可开发票</h4>
                <p class="text-gray-500 text-sm">正规服务流程，支持开具发票，企业个人均可办理</p>
              </div>
            </div>
            
            <div class="flex gap-4">
              <div class="w-10 h-10 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0">
                <i class="fa fa-lock"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">隐私保护、放心找回</h4>
                <p class="text-gray-500 text-sm">严格保密协议，全程加密处理，保障您的信息安全</p>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 客服咨询 -->
        <div class="bg-primary/5 rounded-xl p-5 border border-primary/10 mb-6">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h3 class="font-semibold text-gray-800 mb-1">需要专业帮助？</h3>
              <p class="text-gray-600 text-sm">如果您有任何疑问或需要专业指导，请联系我们的客服团队</p>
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
import { useRouter } from 'vue-router'

const router = useRouter()

const goBack = () => {
  router.push('/user')
}

// 选择服务类型
const selectService = (serviceType) => {
  // 这里可以添加选择服务后的逻辑，例如跳转到支付页面
  console.log('选择了图片视频服务类型:', serviceType)
  // 示例：router.push(`/media-payment?type=${serviceType}`)
}

const goToChat = () => {
  router.push({ name: 'ChatPage', params: { serviceType: '图片视频恢复咨询' } })
}
</script>
<style scoped>
.text-primary { color: #2563eb; }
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
    
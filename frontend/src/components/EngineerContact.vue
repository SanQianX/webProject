<template>
  <div class="bg-gray-50 min-h-screen flex flex-col">
    <!-- 头部导航 -->
    <header class="bg-white border-b border-gray-200 py-3 px-4 shadow-sm">
      <div class="max-w-6xl mx-auto flex justify-between items-center">
        <button 
          class="text-gray-600 hover:text-primary transition-colors mr-2"
          @click="goBack"
        >
          <i class="fa fa-arrow-left"></i>
        </button>
        <h1 class="text-xl font-bold text-primary">工程师一对一指导</h1>
        <div></div>
      </div>
    </header>

    <!-- 主要内容 -->
    <main class="flex-1 px-4 py-6">
      <div class="max-w-3xl mx-auto">
        <!-- 服务介绍 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <h2 class="text-xl font-bold text-primary mb-3">专业工程师一对一指导服务</h2>
          <p class="text-gray-600 mb-4">
            填写以下信息，我们的专业工程师将尽快与您联系，为您提供一对一的远程指导服务，解决您的数据恢复难题。
          </p>
          <div class="flex flex-wrap gap-2">
            <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">远程协助</span>
            <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">操作指导</span>
            <span class="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full">问题排查</span>
          </div>
        </div>
        
        <!-- 联系信息表单 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <h3 class="text-gray-800 font-semibold mb-6">请填写您的联系信息</h3>
          
          <div class="space-y-4">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label class="block text-sm text-gray-600 mb-1" for="name">姓名 <span class="text-red-500">*</span></label>
                <input 
                  type="text" 
                  id="name" 
                  v-model="form.name"
                  class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary" 
                  placeholder="请输入您的姓名" 
                  required
                >
              </div>
              <div>
                <label class="block text-sm text-gray-600 mb-1" for="phone">手机号码 <span class="text-red-500">*</span></label>
                <input 
                  type="tel" 
                  id="phone" 
                  v-model="form.phone"
                  class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary" 
                  placeholder="请输入您的手机号码" 
                  required
                >
              </div>
            </div>
            
            <div>
              <label class="block text-sm text-gray-600 mb-1" for="email">电子邮箱</label>
              <input 
                type="email" 
                id="email" 
                v-model="form.email"
                class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary" 
                placeholder="请输入您的电子邮箱（选填）"
              >
            </div>
            
            <div>
              <label class="block text-sm text-gray-600 mb-1" for="service-type">服务类型 <span class="text-red-500">*</span></label>
              <select 
                id="service-type" 
                v-model="form.serviceType"
                class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary" 
                required
              >
                <option value="">请选择服务类型</option>
                <option value="chat">聊天记录恢复指导</option>
                <option value="photo">图片视频恢复指导</option>
                <option value="file">文件数据恢复指导</option>
                <option value="other">其他数据恢复问题</option>
              </select>
            </div>
            
            <div>
              <label class="block text-sm text-gray-600 mb-1" for="description">问题描述 <span class="text-red-500">*</span></label>
              <textarea 
                id="description" 
                v-model="form.description"
                class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary" 
                rows="4" 
                placeholder="请详细描述您遇到的问题，例如：我误删了手机里的照片，尝试了多种方法都无法恢复..." 
                required
              ></textarea>
            </div>
            
            <div>
              <label class="block text-sm text-gray-600 mb-1" for="contact-time">方便联系的时间</label>
              <select 
                id="contact-time" 
                v-model="form.contactTime"
                class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary"
              >
                <option value="">请选择方便联系的时间</option>
                <option value="morning">上午 (9:00-12:00)</option>
                <option value="afternoon">下午 (13:00-18:00)</option>
                <option value="evening">晚上 (19:00-21:00)</option>
                <option value="anytime">任何时间都可以</option>
              </select>
            </div>
          </div>
        </div>
        
        <!-- 服务保障 -->
        <div class="bg-white rounded-xl p-6 border border-gray-100 card-shadow mb-6">
          <h3 class="text-gray-800 font-semibold mb-4">服务保障</h3>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div class="flex items-start gap-3">
              <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0 mt-0.5">
                <i class="fa fa-clock-o"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">快速响应</h4>
                <p class="text-gray-500 text-sm">工作时间内提交的请求，工程师将在2小时内与您联系</p>
              </div>
            </div>
            
            <div class="flex items-start gap-3">
              <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0 mt-0.5">
                <i class="fa fa-lock"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">隐私保护</h4>
                <p class="text-gray-500 text-sm">严格保密您的个人信息和数据内容，不会泄露给第三方</p>
              </div>
            </div>
            
            <div class="flex items-start gap-3">
              <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0 mt-0.5">
                <i class="fa fa-user"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">专业服务</h4>
                <p class="text-gray-500 text-sm">5年以上经验的专业工程师提供一对一指导服务</p>
              </div>
            </div>
            
            <div class="flex items-start gap-3">
              <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0 mt-0.5">
                <i class="fa fa-check-circle"></i>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">问题解决</h4>
                <p class="text-gray-500 text-sm">直到您的问题得到解决，提供持续的技术支持</p>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 提交按钮 -->
        <div class="sticky bottom-0 bg-white border-t border-gray-200 p-4 rounded-t-xl shadow-lg mb-4">
          <div class="max-w-3xl mx-auto">
            <button 
              class="py-3 px-8 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors text-sm font-medium w-full"
              @click="submitForm"
            >
              提交申请，工程师将尽快联系我
            </button>
            <p class="text-gray-500 text-xs text-center mt-2">
              提交即表示您同意我们的<a href="#" class="text-primary">服务条款</a>和<a href="#" class="text-primary">隐私政策</a>
            </p>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

// 表单数据绑定
const form = ref({
  name: '',
  phone: '',
  email: '',
  serviceType: '',
  description: '',
  contactTime: ''
})

// 返回上一页
const goBack = () => {
  router.back()
}

// 提交表单
const submitForm = () => {
  // 表单验证
  const { name, phone, serviceType, description } = form.value
  
  if (!name.trim()) {
    alert('请填写您的姓名')
    return
  }
  
  if (!phone.trim() || !/^1[3-9]\d{9}$/.test(phone.trim())) {
    alert('请填写正确的手机号码')
    return
  }
  
  if (!serviceType) {
    alert('请选择服务类型')
    return
  }
  
  if (!description.trim()) {
    alert('请描述您遇到的问题')
    return
  }
  
  // 模拟表单提交（实际项目中替换为接口请求）
  console.log('表单提交数据:', form.value)
  alert('申请提交成功！我们的工程师将尽快与您联系，请保持手机畅通。')
  
  // 提交成功后可跳转（根据需求调整）
  // router.push('/user')
}
</script>

<style scoped>
.text-primary {
  color: #2563eb;
}

.card-shadow {
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
}
</style>
    
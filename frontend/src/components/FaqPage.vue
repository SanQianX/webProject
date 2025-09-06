<template>
  <div class="bg-gray-50 min-h-screen">
    <!-- 头部导航 -->
    <header class="bg-white border-b border-gray-200 py-3 px-4 shadow-sm sticky top-0 z-10">
      <div class="max-w-6xl mx-auto flex justify-between items-center">
        <button 
          class="text-gray-600 hover:text-primary transition-colors"
          @click="goBack"
        >
          <i class="fa fa-arrow-left"></i>
        </button>
        <h1 class="text-xl font-bold text-primary">常见问题</h1>
        <div></div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="px-4 py-6 max-w-4xl mx-auto">
      <!-- 搜索框 -->
      <div class="bg-white rounded-xl p-4 card-shadow mb-6">
        <div class="relative">
          <input 
            v-model="searchKeyword"
            type="text"
            placeholder="输入关键词搜索问题（如：恢复失败、价格）"
            class="w-full pl-10 pr-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/30 focus:border-primary transition-all"
          >
          <i class="fa fa-search absolute left-3 top-1/2 -translate-y-1/2 text-gray-400"></i>
        </div>
      </div>

      <!-- 问题分类 -->
      <div class="flex flex-wrap gap-2 mb-6">
        <button 
          v-for="(category, index) in categories"
          :key="index"
          :class="activeCategory === index ? 'bg-primary text-white' : 'bg-white text-gray-600 border border-gray-200'"
          class="px-4 py-1.5 rounded-lg text-sm hover:shadow-sm transition-all"
          @click="activeCategory = index"
        >
          {{ category }}
        </button>
      </div>

      <!-- 问题列表 -->
      <div class="bg-white rounded-xl card-shadow overflow-hidden">
        <div 
          v-for="(item, idx) in filteredFaqs"
          :key="idx"
          class="border-b border-gray-100 last:border-b-0"
        >
          <button 
            class="w-full px-6 py-4 flex justify-between items-center text-left focus:outline-none"
            @click="activeFaq = activeFaq === idx ? -1 : idx"
          >
            <span class="font-medium text-gray-800">{{ item.question }}</span>
            <i 
              class="fa" 
              :class="activeFaq === idx ? 'fa-chevron-up text-primary' : 'fa-chevron-down text-gray-400'"
            ></i>
          </button>
          <!-- 答案区域（折叠/展开） -->
          <div 
            v-if="activeFaq === idx"
            class="px-6 pb-4 text-gray-600 text-sm leading-relaxed"
          >
            {{ item.answer }}
          </div>
        </div>

        <!-- 无结果提示 -->
        <div v-if="filteredFaqs.length === 0" class="px-6 py-10 text-center text-gray-500">
          <i class="fa fa-search-minus text-2xl mb-2"></i>
          <p>未找到相关问题，请尝试其他关键词</p>
        </div>
      </div>

      <!-- 仍有疑问 -->
      <div class="mt-8 bg-primary/5 rounded-xl p-5 border border-primary/10 text-center">
        <h3 class="font-medium text-gray-800 mb-2">仍有其他疑问？</h3>
        <p class="text-gray-600 text-sm mb-4">我们的客服团队随时为您提供帮助</p>
        <button 
          class="px-5 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors text-sm"
          @click="goToChat"
        >
          <i class="fa fa-comments-o mr-1"></i> 联系在线客服
        </button>
      </div>
    </main>
  </div>
</template>

<script setup>

import { useRouter } from 'vue-router' 
import { ref, computed } from 'vue'    

const router = useRouter()

// 搜索关键词
const searchKeyword = ref('')
// 活跃分类索引
const activeCategory = ref(0)
// 活跃问题索引（-1表示无活跃）
const activeFaq = ref(-1)

// 问题分类
const categories = ref([
  '全部问题', 
  '恢复流程', 
  '价格相关', 
  '数据安全', 
  '设备支持', 
  '售后保障'
])

// 常见问题数据
const faqs = ref([
  {
    category: 1, // 恢复流程
    question: '数据恢复需要多长时间？',
    answer: '根据故障类型和数据量不同，恢复时间有所差异：普通误删/格式化恢复通常24-48小时；硬件故障（如硬盘坏道）恢复3-5天；加急服务可缩短至6-12小时（需额外支付加急费用）。工程师会在检测后给出具体时间预估。'
  },
  {
    category: 2, // 价格相关
    question: '数据恢复的费用是多少？',
    answer: '费用根据恢复类型和难度定价：基础检测69-89元（仅检测不恢复）；普通恢复299-599元（误删/格式化）；硬件故障恢复599-3999元（如硬盘开盘、SSD固件修复）；具体价格以工程师检测评估后报价为准，恢复不成功不收取费用。'
  },
  {
    category: 3, // 数据安全
    question: '恢复过程中我的数据会泄露吗？',
    answer: '不会。我们有严格的隐私保护机制：1）所有工程师签署保密协议；2）恢复过程采用加密环境，仅授权人员可访问；3）用户确认接收数据后，72小时内删除所有备份；4）支持签署正式保密协议，保障企业/个人敏感数据安全。'
  },
  {
    category: 4, // 设备支持
    question: '支持哪些设备的数据恢复？',
    answer: '目前支持的设备包括：1）电脑存储：机械硬盘（HDD）、固态硬盘（SSD）、笔记本硬盘；2）移动存储：SD卡、TF卡、U盘、CF卡、记忆棒；3）移动设备：手机（iOS/Android）、平板、行车记录仪、相机存储卡等。'
  },
  {
    category: 5, // 售后保障
    question: '恢复后的数据有售后保障吗？',
    answer: '有。恢复完成后提供7天售后保障：1）若恢复的数据出现损坏或缺失，可免费重新恢复；2）提供数据验证指导，确保恢复的数据可正常使用；3）赠送1次免费数据备份建议服务，帮助您避免再次丢失数据。'
  },
  {
    category: 1, // 恢复流程
    question: '数据恢复需要提供哪些信息？',
    answer: '需要提供的基础信息包括：1）设备型号（如硬盘型号、手机型号）；2）故障描述（如误删时间、是否格式化、设备是否能识别）；3）目标数据类型（如照片、文档、视频）；4）联系方式（用于沟通进度和交付数据）。无需提供设备密码（如手机锁屏密码），保护您的设备安全。'
  }
])

// 筛选后的问题（按分类+搜索关键词）
const filteredFaqs = computed(() => {
  return faqs.value.filter(item => {
    // 分类筛选（0表示全部）
    const categoryMatch = activeCategory.value === 0 || item.category === activeCategory.value
    // 关键词筛选（不区分大小写）
    const keywordMatch = searchKeyword.value === '' 
      ? true 
      : item.question.toLowerCase().includes(searchKeyword.value.toLowerCase()) 
        || item.answer.toLowerCase().includes(searchKeyword.value.toLowerCase())
    return categoryMatch && keywordMatch
  })
})

// 返回上一页
const goBack = () => {
  router.back()
}

// 跳转至客服页面
const goToChat = () => {
  setActive('service')
  router.push({
    name: 'ChatPage',
    params: { serviceType: '人工客服咨询' }
  })
}
</script>

<style scoped>
.text-primary { color: #2563eb; }
.card-shadow { box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06); }
</style>
    
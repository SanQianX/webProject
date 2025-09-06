<template>
  <div class="bg-gray-50 min-h-screen flex flex-col">
    <!-- 头部导航 -->
    <header class="bg-white border-b border-gray-200 py-3 px-4 shadow-sm sticky top-0 z-10">
      <div class="max-w-6xl mx-auto flex justify-between items-center">
        <button 
          class="text-gray-600 hover:text-primary transition-colors"
          @click="goBack"
        >
          <i class="fa fa-arrow-left"></i>
        </button>
        <h1 class="text-xl font-bold text-primary">联系客服</h1>
        <div></div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="flex-1 px-4 py-6 max-w-4xl mx-auto">
      <!-- 客服状态与联系方式 -->
      <div class="bg-white rounded-xl p-5 card-shadow mb-6">
        <div class="flex items-center gap-3 mb-4">
          <div class="w-2 h-2 rounded-full bg-green-500 animate-pulse"></div>
          <span class="font-medium text-gray-800">客服在线（工作时间：9:00-22:00）</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <!-- 在线聊天 -->
          <div class="border border-gray-100 rounded-lg p-4 text-center hover:border-primary/30 transition-colors cursor-pointer" @click="showChatWindow = true">
            <div class="w-12 h-12 rounded-full bg-primary/10 text-primary flex items-center justify-center mx-auto mb-3">
              <i class="fa fa-comments-o text-xl"></i>
            </div>
            <h3 class="font-medium text-gray-800 mb-1">在线聊天</h3>
            <p class="text-gray-500 text-xs">实时沟通，1分钟内响应</p>
          </div>

          <!-- 电话客服 -->
          <div class="border border-gray-100 rounded-lg p-4 text-center hover:border-primary/30 transition-colors cursor-pointer">
            <div class="w-12 h-12 rounded-full bg-primary/10 text-primary flex items-center justify-center mx-auto mb-3">
              <i class="fa fa-phone text-xl"></i>
            </div>
            <h3 class="font-medium text-gray-800 mb-1">电话客服</h3>
            <p class="text-gray-500 text-xs">400-123-4567（免费通话）</p>
          </div>

          <!-- 微信客服 -->
          <div class="border border-gray-100 rounded-lg p-4 text-center hover:border-primary/30 transition-colors">
            <div class="w-12 h-12 rounded-full bg-primary/10 text-primary flex items-center justify-center mx-auto mb-3">
              <i class="fa fa-weixin text-xl"></i>
            </div>
            <h3 class="font-medium text-gray-800 mb-1">微信客服</h3>
            <p class="text-gray-500 text-xs">扫码添加，获取一对一服务</p>
            <div class="mt-2 w-24 h-24 mx-auto bg-gray-100 rounded-lg flex items-center justify-center">
              <span class="text-gray-400 text-xs">微信二维码位置</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 在线聊天窗口（默认隐藏） -->
      <div v-if="showChatWindow" class="bg-white rounded-xl card-shadow h-[500px] flex flex-col overflow-hidden">
        <!-- 聊天头部 -->
        <div class="border-b border-gray-100 px-5 py-3 flex justify-between items-center">
          <div class="flex items-center gap-2">
            <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center">
              <i class="fa fa-user"></i>
            </div>
            <span class="font-medium text-gray-800">在线客服-小A</span>
          </div>
          <button class="text-gray-400 hover:text-gray-600" @click="showChatWindow = false">
            <i class="fa fa-times"></i>
          </button>
        </div>

        <!-- 聊天内容区 -->
        <div class="flex-1 px-5 py-4 overflow-y-auto bg-gray-50 space-y-4" ref="chatContainer">
          <!-- 客服消息 -->
          <div class="flex gap-2">
            <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0 mt-1">
              <i class="fa fa-headphones"></i>
            </div>
            <div class="max-w-[80%]">
              <div class="bg-white rounded-lg rounded-tl-none px-4 py-2 text-gray-700 text-sm shadow-sm">
                您好！我是数据恢复服务客服，请问有什么可以帮您？
              </div>
              <p class="text-gray-400 text-xs mt-1">09:30</p>
            </div>
          </div>

          <!-- 用户消息（示例） -->
          <div class="flex gap-2 justify-end" v-for="(msg, idx) in userMessages" :key="idx">
            <div class="max-w-[80%] text-right">
              <div class="bg-primary text-white rounded-lg rounded-tr-none px-4 py-2 text-sm">
                {{ msg.content }}
              </div>
              <p class="text-gray-400 text-xs mt-1">{{ msg.time }}</p>
            </div>
            <div class="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center flex-shrink-0 mt-1">
              <i class="fa fa-user-o text-gray-500"></i>
            </div>
          </div>
        </div>

        <!-- 消息输入区 -->
        <div class="border-t border-gray-100 px-5 py-3">
          <div class="flex gap-2">
            <textarea 
              v-model="inputMessage"
              placeholder="请输入您的问题..."
              class="flex-1 px-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/30 focus:border-primary resize-none h-14"
            ></textarea>
            <button 
              class="w-10 h-10 rounded-full bg-primary text-white flex items-center justify-center hover:bg-primary/90 transition-colors"
              @click="sendMessage"
              :disabled="!inputMessage.trim()"
            >
              <i class="fa fa-paper-plane"></i>
            </button>
          </div>
          <div class="flex gap-3 mt-2 text-gray-400">
            <button class="hover:text-primary transition-colors">
              <i class="fa fa-paperclip"></i>
            </button>
            <button class="hover:text-primary transition-colors">
              <i class="fa fa-smile-o"></i>
            </button>
          </div>
        </div>
      </div>

      <!-- 常见问题快捷入口 -->
      <div v-else class="bg-white rounded-xl p-5 card-shadow">
        <h3 class="font-medium text-gray-800 mb-3">常见问题快捷解答</h3>
        <div class="space-y-2">
          <button 
            class="w-full text-left px-3 py-2 hover:bg-gray-50 rounded-lg text-gray-600 text-sm transition-colors"
            @click="goToFaq"
          >
            <i class="fa fa-angle-right text-primary mr-2"></i> 数据恢复需要多长时间？
          </button>
          <button 
            class="w-full text-left px-3 py-2 hover:bg-gray-50 rounded-lg text-gray-600 text-sm transition-colors"
            @click="goToFaq"
          >
            <i class="fa fa-angle-right text-primary mr-2"></i> 恢复失败会收费吗？
          </button>
          <button 
            class="w-full text-left px-3 py-2 hover:bg-gray-50 rounded-lg text-gray-600 text-sm transition-colors"
            @click="goToFaq"
          >
            <i class="fa fa-angle-right text-primary mr-2"></i> 如何判断数据是否可恢复？
          </button>
          <button 
            class="w-full text-left px-3 py-2 hover:bg-gray-50 rounded-lg text-gray-600 text-sm transition-colors"
            @click="goToFaq"
          >
            <i class="fa fa-angle-right text-primary mr-2"></i> 恢复后的数据如何交付？
          </button>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

// 显示聊天窗口状态
const showChatWindow = ref(false)
// 输入框消息
const inputMessage = ref('')
// 用户消息列表
const userMessages = ref([
  { content: '我的SD卡误删了照片，能恢复吗？', time: '09:32' }
])
// 聊天内容容器（用于滚动到底部）
const chatContainer = ref(null)

// 返回上一页
const goBack = () => {
  router.back()
}

// 跳转至常见问题页面
const goToFaq = () => {
  router.push('/faq')
}

// 发送消息
const sendMessage = () => {
  const message = inputMessage.value.trim()
  if (!message) return

  // 添加用户消息
  userMessages.value.push({
    content: message,
    time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
  })

  // 清空输入框
  inputMessage.value = ''

  // 滚动到底部
  nextTick(() => {
    if (chatContainer.value) {
      chatContainer.value.scrollTop = chatContainer.value.scrollHeight
    }

    // 模拟客服回复（2秒后）
    setTimeout(() => {
      // 这里可替换为真实接口请求客服回复
      const replies = [
        '您好！SD卡误删的照片通常可以恢复，请问误删后是否有向卡中写入新数据？',
        '若未写入新数据，回收率可达90%以上，您可以选择“存储卡恢复”服务进行检测',
        '检测完成后工程师会告知具体可恢复的文件数量和费用，恢复不成功不收费'
      ]
      const randomReply = replies[Math.floor(Math.random() * replies.length)]
      
      // 插入客服回复（实际项目中需通过DOM操作添加，此处简化）
      const container = chatContainer.value
      const replyHtml = `
        <div class="flex gap-2">
          <div class="w-8 h-8 rounded-full bg-primary/10 text-primary flex items-center justify-center flex-shrink-0 mt-1">
            <i class="fa fa-headphones"></i>
          </div>
          <div class="max-w-[80%]">
            <div class="bg-white rounded-lg rounded-tl-none px-4 py-2 text-gray-700 text-sm shadow-sm">
              ${randomReply}
            </div>
            <p class="text-gray-400 text-xs mt-1">${new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}</p>
          </div>
        </div>
      `
      container.insertAdjacentHTML('beforeend', replyHtml)
      container.scrollTop = container.scrollHeight
    }, 2000)
  })
}
</script>

<style scoped>
.text-primary { color: #2563eb; }
.card-shadow { box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06); }
.animate-pulse { animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite; }
@keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
</style>
    
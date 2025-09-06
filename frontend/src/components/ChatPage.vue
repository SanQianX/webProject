<template>
  <!-- 外层容器：Flex垂直布局，确保底部导航固定在底部 -->
  <div class="flex flex-col h-screen max-w-4xl mx-auto bg-white shadow-md">
    <!-- 聊天头部 -->
    <header class="bg-blue-600 text-white py-3 px-4">
      <div class="flex justify-between items-center">
        <div class="flex items-center gap-2">
          <i class="fa fa-comments text-lg"></i>
          <h1 class="text-lg font-semibold">{{ serviceName }}</h1>
        </div>
        <div class="text-sm opacity-90">在线客服</div>
      </div>
    </header>
    
    <!-- 聊天内容区域：占满剩余空间，可滚动 -->
    <main class="flex-1 p-4 overflow-y-auto bg-gray-50" ref="chatContent">
      <!-- 加载状态 -->
      <div v-if="loading" class="flex justify-center items-center h-32">
        <div class="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full animate-spin"></div>
      </div>
      
      <!-- 聊天记录 -->
      <div v-else class="flex flex-col gap-4">
        <!-- 日期分隔线 -->
        <div v-if="showDateSeparator" class="flex justify-center my-2">
          <span class="bg-gray-200 text-gray-600 text-xs px-3 py-1 rounded-full">
            {{ formatDate(new Date()) }}
          </span>
        </div>
        
        <!-- 消息列表 -->
        <div 
          v-for="(msg, index) in messageList" 
          :key="msg.id"
          class="flex items-start"
        >
          <!-- 客服消息：头像在左，内容在右 -->
          <template v-if="msg.sender !== 'user'">
            <!-- 客服头像 -->
            <div class="w-9 h-9 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center mr-3 flex-shrink-0">
              <i class="fa fa-headset"></i>
            </div>
            
            <!-- 消息内容区 -->
            <div class="max-w-[80%]">
              <!-- 消息元信息（名称+时间） -->
              <div class="text-xs text-gray-500 mb-1 flex items-center gap-2">
                <span class="font-medium">客服</span>
                <span>{{ formatTime(msg.created_at) }}</span>
              </div>
              
              <!-- 消息气泡 -->
              <div class="bg-white rounded-lg rounded-tl-none px-4 py-2 shadow-sm text-gray-800">
                <p>{{ msg.content }}</p>
              </div>
            </div>
          </template>
          
          <!-- 用户消息：头像在右，内容在左 -->
          <template v-else>
            <div class="flex-1 flex justify-end">
              <!-- 消息内容区 -->
              <div class="max-w-[80%] text-right">
                <!-- 消息元信息（时间） -->
                <div class="text-xs text-gray-500 mb-1">
                  {{ formatTime(msg.created_at) }}
                </div>
                
                <!-- 消息气泡 -->
                <div class="bg-blue-600 text-white rounded-lg rounded-tr-none px-4 py-2 shadow-sm">
                  <p>{{ msg.content }}</p>
                </div>
              </div>
            </div>
            
            <!-- 用户头像 -->
            <div class="w-9 h-9 rounded-full bg-gray-200 text-gray-700 flex items-center justify-center ml-3 flex-shrink-0">
              <i class="fa fa-user"></i>
            </div>
          </template>
        </div>
      </div>
    </main>
    
    <!-- 输入区域 -->
    <div class="border-t border-gray-200 p-3">
      <div class="flex items-end gap-3">
        <textarea 
          v-model="inputMessage"
          class="flex-1 min-h-[40px] max-h-[120px] p-3 border border-gray-300 rounded-full focus:outline-none focus:ring-2 focus:ring-blue-600/50 focus:border-blue-600 resize-none text-sm"
          rows="1"
          placeholder="请输入消息..."
          @input="adjustTextareaHeight"
          @keydown.enter.exact="sendMessage"
          @keydown.enter.shift="addNewline"
        ></textarea>
        <button 
          class="w-10 h-10 bg-blue-600 text-white rounded-full flex items-center justify-center hover:bg-blue-700 transition-colors disabled:bg-blue-300 disabled:cursor-not-allowed"
          :disabled="!inputMessage.trim() || sending"
          @click="sendMessage"
        >
          <i class="fa fa-paper-plane"></i>
        </button>
      </div>
    </div>

    <!-- 底部导航栏：固定在页面底部 -->
    <footer class="bg-white border-t border-gray-200 py-2">
      <div class="flex justify-around">
        <!-- 首页按钮：跳转回主页面 -->
        <button 
          class="flex flex-col items-center text-sm font-medium transition-colors"
          :class="activeTab === 'home' ? 'text-blue-600' : 'text-gray-500 hover:text-blue-600'"
          @click="handleNav('home')"
        >
          <i class="fa fa-home text-lg mb-1"></i>
          <span>首页</span>
        </button>
        
        <!-- 客服按钮：当前页面，保持高亮 -->
        <button 
          class="flex flex-col items-center text-sm font-medium transition-colors"
          :class="activeTab === 'service' ? 'text-blue-600' : 'text-gray-500 hover:text-blue-600'"
          @click="handleNav('service')"
        >
          <i class="fa fa-comments text-lg mb-1"></i>
          <span>客服</span>
        </button>
        
        <!-- 我的按钮：可扩展跳转逻辑 -->
        <button 
          class="flex flex-col items-center text-sm font-medium transition-colors"
          :class="activeTab === 'mine' ? 'text-blue-600' : 'text-gray-500 hover:text-blue-600'"
          @click="handleNav('mine')"
        >
          <i class="fa fa-user text-lg mb-1"></i>
          <span>我的</span>
        </button>
      </div>
    </footer>
  </div>
</template>

<script>
import { getChatHistory, sendChatMessage } from '../api/index.js';

export default {
  name: 'ChatComponent',
  props: {
    serviceType: {
      type: String,
      required: true,
      validator: value => ['consult', 'recovery'].includes(value),
    },
  },
  data() {
    return {
      inputMessage: '',      // 输入的消息内容
      messageList: [],       // 聊天记录列表（从数据库读取）
      loading: true,         // 加载状态
      sending: false,        // 发送状态
      userId: localStorage.getItem('userId') || '',
      showDateSeparator: true, // 是否显示日期分隔线
      activeTab: 'service'   // 底部导航活跃状态（默认客服页）
    };
  },
  computed: {
    // 服务名称：根据传入的serviceType动态生成
    serviceName() {
      return this.serviceType === 'consult' ? '咨询查询服务' : '高级恢复服务';
    },
  },
  async mounted() {
    // 1. 加载数据库中的聊天记录
    await this.loadChatHistory();
    // 2. 初始化文本框高度
    this.adjustTextareaHeight();
    // 3. 监听窗口缩放，确保滚动到底部
    window.addEventListener('resize', this.scrollToBottom);
    // 4. 恢复导航状态（若有本地存储）
    const savedTab = localStorage.getItem('activeNavItem');
    if (savedTab) this.activeTab = savedTab;
  },
  beforeUnmount() {
    // 移除监听，避免内存泄漏
    window.removeEventListener('resize', this.scrollToBottom);
  },
  methods: {
    // 调整文本框高度（限制最大高度）
    adjustTextareaHeight() {
      const textarea = this.$el.querySelector('textarea');
      if (textarea) {
        textarea.style.height = 'auto';
        // 限制最大高度为5倍根字体大小（适配不同屏幕）
        const maxHeight = parseFloat(getComputedStyle(document.documentElement).fontSize) * 5;
        textarea.style.height = Math.min(textarea.scrollHeight, maxHeight) + 'px';
      }
    },
    
    // 手动添加换行（Shift+Enter）
    addNewline() {
      this.inputMessage += '\n';
      this.$nextTick(() => this.adjustTextareaHeight());
    },
    
    // 格式化时间（时分，如：14:30）
    formatTime(timestamp) {
      const date = new Date(timestamp);
      return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    },
    
    // 格式化日期（年月日，如：2024年5月20日）
    formatDate(date) {
      return date.toLocaleDateString('zh-CN', { 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
      });
    },

    // 加载聊天历史（从数据库读取，保留原逻辑）
    async loadChatHistory() {
      try {
        this.loading = true;
        const response = await getChatHistory({
          userId: this.userId,
          serviceType: this.serviceType,
        });

        // 处理消息列表：映射sender字段并按时间排序
        this.messageList = response.data
          .map(msg => ({
            ...msg,
            sender: msg.sender_type === 'user' ? 'user' : 'service'
          }))
          .sort((a, b) => new Date(a.created_at) - new Date(b.created_at));

        // 加载完成后滚动到最新消息
        this.scrollToBottom();
      } catch (error) {
        console.error('加载聊天记录失败', error);
        alert('加载聊天记录失败，请重试');
      } finally {
        this.loading = false;
      }
    },

    // 发送消息（提交到数据库，保留原逻辑）
    async sendMessage() {
      const content = this.inputMessage.trim();
      if (!content) return;

      this.sending = true;
      try {
        // 调用API发送消息到数据库
        const response = await sendChatMessage({
          userId: this.userId,
          serviceType: this.serviceType,
          content,
          sender_type: 'user',
        });

        // 将用户消息添加到本地列表（无需模拟客服回复）
        this.messageList.push({ 
          ...response.data, 
          sender: 'user',
          created_at: new Date().toISOString()
        });
        
        // 清空输入框并重置高度
        this.inputMessage = '';
        this.adjustTextareaHeight();
        // 滚动到最新消息
        this.scrollToBottom();
      } catch (error) {
        console.error('发送消息失败', error);
        alert('发送消息失败，请重试');
      } finally {
        this.sending = false;
      }
    },

    // 滚动到最新消息
    scrollToBottom() {
      this.$nextTick(() => {
        const chatContent = this.$refs.chatContent;
        if (chatContent) {
          chatContent.scrollTop = chatContent.scrollHeight;
        }
      });
    },

    // 底部导航点击处理（跳转页面）
    handleNav(tab) {
      // 更新活跃状态并存储到本地
      this.activeTab = tab;
      localStorage.setItem('activeNavItem', tab);
      
      // 根据导航项跳转对应页面（需与你的路由配置匹配）
      switch (tab) {
        case 'home':
          // 跳转回主页面（服务中心），请确认你的主页面路由路径
          this.$router.push('/user'); 
          break;
        case 'service':
          // 当前已是客服页，无需跳转
          break;
        case 'mine':
          // 跳转"我的"页面（需根据你的实际路由调整路径）
          this.$router.push('/user-center'); 
          break;
      }
    }
  },
};
</script>

<style scoped>
/* 仅保留必要的全局样式引入，其余用Tailwind */
@import url('https://cdn.jsdelivr.net/npm/font-awesome@4.7.0/css/font-awesome.min.css');
@import url('https://cdn.tailwindcss.com');

/* 滚动条美化（补充Tailwind未覆盖的样式） */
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

/* 加载动画（Tailwind原生animate-spin已覆盖，无需额外定义） */
</style>

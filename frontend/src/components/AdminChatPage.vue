<template>
  <div class="app-container">
    <!-- 左侧会话列表 -->
    <div 
      class="conversations-panel" 
      :class="{ active: isMobile && showConversationsPanel }"
    >
      <div class="panel-header">
        <div class="panel-title">客户会话</div>
        <div class="search-bar">
          <span class="search-icon icon-search"></span>
          <input 
            type="text" 
            class="search-input" 
            placeholder="搜索客户..."
            v-model="searchQuery"
            @input="filterConversations"
          >
        </div>
      </div>
      
      <div class="conversations-list">
        <!-- 无用户数据时显示 -->
        <div class="empty-state" v-if="filteredConversations.length === 0">
          <div class="empty-icon">👥</div>
          <div class="empty-text">没有找到用户</div>
        </div>
        
        <!-- 遍历用户会话 -->
        <div 
          class="conversation-item"
          :class="{ active: conversation.id === activeConversationId }"
          v-for="conversation in filteredConversations"
          :key="conversation.id"
          @click="openChat(conversation)"
        >
          <div class="avatar-container">
            <div class="user-avatar" :class="conversation.avatarClass"></div>
            <div class="online-indicator" v-if="conversation.online"></div>
          </div>
          <div class="conversation-info">
            <div class="user-name">{{ conversation.name }}</div>
            <div class="last-message">{{ conversation.lastMessage }}</div>
          </div>
          <div class="conversation-meta">
            <span class="message-time">{{ formatTime(conversation.lastActive) }}</span>
            <span class="unread-count" v-if="conversation.unreadCount > 0">
              {{ conversation.unreadCount }}
            </span>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 右侧聊天区域 -->
    <div class="chat-panel">
      <!-- 聊天面板为空状态 -->
      <div v-if="!activeConversation" class="empty-state">
        <div class="empty-icon">💬</div>
        <div class="empty-title">选择一个客户开始聊天</div>
        <div class="empty-subtitle">从左侧列表中选择一个客户，开始与客户沟通</div>
      </div>
      
      <!-- 聊天面板内容 -->
      <template v-else>
        <div class="chat-header">
          <button class="back-btn" @click="showConversationsPanel = true">←</button>
          <div class="current-chat-info">
            <div class="current-user-avatar" :class="activeConversation.avatarClass"></div>
            <div class="current-user-details">
              <div class="current-user-name">{{ activeConversation.name }}</div>
              <div class="user-status">
                {{ activeConversation.online ? '在线' : '离线' }}
                <template v-if="activeConversation.isTyping"> - 正在输入...</template>
              </div>
            </div>
          </div>
          <div class="chat-actions">
            <button class="action-btn icon-info" title="客户信息" @click="viewCustomerInfo"></button>
            <button class="action-btn icon-more" title="更多选项"></button>
          </div>
        </div>
        
        <div class="chat-messages" ref="messagesContainer">
          <div class="date-separator" v-if="showDateSeparator">
            {{ formatDate(new Date()) }}
          </div>
          
          <div 
            class="message-item"
            :class="{ received: message.sender === 'other', sent: message.sender === 'admin' }"
            v-for="(message, index) in chatMessages"
            :key="message.id || index"
          >
            <div class="message-avatar" :class="message.sender === 'other' ? 'icon-user' : 'icon-admin'"></div>
            <div class="message-content">
              <div class="message-meta">{{ message.time }}</div>
              <div class="message-bubble">
                {{ message.content }}
              </div>
            </div>
          </div>
          
          <div class="message-item received" v-if="activeConversation.isTyping">
            <div class="typing-indicator">
              <div class="typing-dot"></div>
              <div class="typing-dot" style="animation-delay: 0.2s"></div>
              <div class="typing-dot" style="animation-delay: 0.4s"></div>
            </div>
          </div>
        </div>
        
        <div class="chat-input-area">
          <textarea 
            class="message-input" 
            placeholder="输入回复内容..."
            v-model="newMessage"
            @input="adjustTextareaHeight"
            @keydown.enter.exact="sendMessage"
            @keydown.enter.shift="addNewline"
            :disabled="sending"
          ></textarea>
          <button 
            class="send-button icon-send" 
            @click="sendMessage"
            :disabled="!newMessage.trim() || sending"
          ></button>
        </div>
      </template>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { useRouter } from 'vue-router';
// 导入封装的聊天API（复用之前的配置，确保路径统一）
import { getChatHistory, replyMessage } from "@/api/chat.js";

export default {
  name: 'AdminChatPage',
  data() {
    return {
      // 用户数据相关
      users: [],                  // 原始用户列表
      conversations: [],          // 转换后的会话列表
      filteredConversations: [],  // 搜索过滤后的会话
      
      // 聊天状态
      activeConversationId: null,
      activeConversation: null,
      chatMessages: [],
      newMessage: '',
      sending: false,
      searchQuery: '',
      
      // 界面状态
      showConversationsPanel: true,
      isMobile: false,
      showDateSeparator: true,
      currentAdmin: { id: 1 }, // 实际项目中从localStorage获取：localStorage.getItem("adminId")
      // 统一API基础路径（通过Nginx代理，无8000端口）
      baseApi: "/api"
    };
  },
  setup() {
    const router = useRouter();
    return { router };
  },
  watch: {
    // 监听路由参数，自动打开指定聊天
    '$route.query.targetId': {
      handler() {
        const targetId = this.$route.query.targetId;
        if (targetId && this.conversations.length > 0) {
          const targetConv = this.conversations.find(conv => conv.id == targetId);
          if (targetConv) {
            this.openChat(targetConv);
          }
        }
      },
      immediate: true
    },
    
    // 消息列表变化时自动滚动到底部
    chatMessages() {
      this.$nextTick(() => this.scrollToBottom());
    }
  },
  async mounted() {
    // 加载用户列表并转换为会话格式
    await this.loadUsers();
    
    // 检测屏幕尺寸
    this.checkScreenSize();
    window.addEventListener('resize', this.checkScreenSize);

    // 实际项目：从登录状态获取管理员ID（替换硬编码）
    const storedAdminId = localStorage.getItem("adminId");
    if (storedAdminId) {
      this.currentAdmin.id = storedAdminId;
    }
  },
  beforeUnmount() {
    window.removeEventListener('resize', this.checkScreenSize);
  },
  methods: {
    // 加载用户列表并转换为会话格式（修改：使用/api前缀代理）
    async loadUsers() {
      try {
        // 移除8000端口，通过Nginx代理请求：http://localhost/api/users
        const res = await axios.get(`${this.baseApi}/users`);
        this.users = res.data;
        console.log("获取到的用户数量：", this.users.length);
        
        // 将用户数据转换为会话格式
        this.conversations = this.users.map(user => ({
          id: user.id,
          name: user.username,
          online: user.status === 'online',
          isTyping: false,
          lastActive: user.lastActive ? new Date(user.lastActive) : new Date(),
          lastMessage: user.lastMessage || '暂无消息',
          unreadCount: user.unreadCount || 0,
          avatarClass: 'icon-user'
        }));
        
        // 初始化过滤列表
        this.filteredConversations = [...this.conversations];
      } catch (err) {
        console.error("获取用户列表失败", err);
        // 出错时使用测试数据
        this.conversations = [
          {
            id: 1,
            name: '测试用户1',
            online: true,
            isTyping: false,
            lastActive: new Date(),
            lastMessage: '你好，我需要帮助',
            unreadCount: 1,
            avatarClass: 'icon-user'
          },
          {
            id: 2,
            name: '测试用户2',
            online: false,
            isTyping: false,
            lastActive: new Date(Date.now() - 86400000),
            lastMessage: '谢谢，问题已解决',
            unreadCount: 0,
            avatarClass: 'icon-user'
          }
        ];
        this.filteredConversations = [...this.conversations];
      }
    },
    
    // 过滤会话列表（无需修改）
    filterConversations() {
      if (!this.searchQuery) {
        this.filteredConversations = [...this.conversations];
        return;
      }
      
      const query = this.searchQuery.toLowerCase();
      this.filteredConversations = this.conversations.filter(conv => 
        conv.name.toLowerCase().includes(query) || 
        conv.lastMessage.toLowerCase().includes(query)
      );
    },
    
    // 打开聊天会话（修改：使用封装API或/api前缀）
    async openChat(conversation) {
      this.activeConversationId = conversation.id;
      this.activeConversation = conversation;
      this.chatMessages = [];

      try {
        // 方案1：复用封装的getChatHistory（推荐，已自带/api前缀）
        const res = await getChatHistory(user_id);
        
        // 方案2：若未封装API，手动拼接/api前缀（二选一即可）
        // const res = await axios.get(`${this.baseApi}/chat/messages/history`, {
        //   params: { user_id: conversation.id }
        // });
        
        this.chatMessages = res.data.map(msg => ({
          id: msg.id,
          sender: msg.sender_type === "admin" ? "admin" : "other",
          content: msg.content,
          time: new Date(msg.created_at).toLocaleTimeString([], { 
            hour: '2-digit', 
            minute: '2-digit' 
          })
        }));
        
        // 移动设备上切换到聊天面板
        if (this.isMobile) {
          this.showConversationsPanel = false;
        }
        
        // 标记为已读
        this.markAsRead(conversation.id);
        
      } catch (err) {
        console.error("获取聊天记录失败", err);
        // 出错时显示测试消息
        this.chatMessages = [
          {
            id: 1,
            sender: 'other',
            content: '你好，我有一个问题需要咨询',
            time: '10:30'
          }
        ];
      }

      this.newMessage = "";
      this.$nextTick(() => this.scrollToBottom());
    },
    
    // 发送消息（修改：使用封装API或/api前缀）
    async sendMessage() {
      const content = this.newMessage.trim();
      if (!content || !this.activeConversation) return;

      this.sending = true;

      try {
        // 方案1：复用封装的replyMessage（推荐，已自带/api前缀）
        const res = await replyMessage(
          this.currentAdmin.id,    // 管理员ID
          this.activeConversation.id, // 用户ID
          content                  // 消息内容
        );
        
        // 方案2：若未封装API，手动拼接/api前缀（二选一即可）
        // const res = await axios.post(
        //   `${this.baseApi}/chat/admin/reply`,
        //   new URLSearchParams({
        //     admin_id: this.currentAdmin.id,
        //     user_id: this.activeConversation.id,
        //     content
        //   }),
        //   { headers: { "Content-Type": "application/x-www-form-urlencoded" } }
        // );

        // 添加到本地消息列表
        this.chatMessages.push({
          id: res.data.id,
          sender: "admin",
          content: res.data.content,
          time: new Date(res.data.created_at).toLocaleTimeString([], { 
            hour: '2-digit', 
            minute: '2-digit' 
          })
        });

        // 更新会话列表中的最后一条消息
        const convIndex = this.conversations.findIndex(c => c.id === this.activeConversation.id);
        if (convIndex !== -1) {
          this.conversations[convIndex].lastMessage = content;
          this.conversations[convIndex].lastActive = new Date();
        }

        this.newMessage = "";
        this.adjustTextareaHeight();

      } catch (err) {
        console.error("发送消息失败", err);
        alert("发送消息失败，请重试");
      } finally {
        this.sending = false;
      }
    },
    
    // 标记已读（修改：使用/api前缀代理）
    async markAsRead(conversationId) {
      try {
        // 移除8000端口，通过Nginx代理请求：http://localhost/api/chat/mark-as-read
        await axios.post(
          `${this.baseApi}/chat/mark-as-read`,
          new URLSearchParams({
            admin_id: this.currentAdmin.id,
            user_id: conversationId
          }),
          { headers: { "Content-Type": "application/x-www-form-urlencoded" } }
        );
        
        const conversation = this.conversations.find(conv => conv.id === conversationId);
        if (conversation) {
          conversation.unreadCount = 0;
        }
      } catch (err) {
        console.error("标记已读失败", err);
      }
    },
    
    // 以下辅助方法无需修改
    adjustTextareaHeight() {
      const textarea = this.$el.querySelector('.message-input');
      if (textarea) {
        textarea.style.height = 'auto';
        textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px';
      }
    },
    
    addNewline() {
      this.newMessage += '\n';
      this.$nextTick(() => this.adjustTextareaHeight());
    },
    
    scrollToBottom() {
      const container = this.$refs.messagesContainer;
      if (container) {
        container.scrollTop = container.scrollHeight;
      }
    },
    
    formatTime(timestamp) {
      const date = new Date(timestamp);
      const now = new Date();
      
      if (date.toDateString() === now.toDateString()) {
        return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
      }
      
      const yesterday = new Date(now);
      yesterday.setDate(now.getDate() - 1);
      if (date.toDateString() === yesterday.toDateString()) {
        return '昨天';
      }
      
      return `${date.getMonth() + 1}-${date.getDate()}`;
    },
    
    formatDate(date) {
      return date.toLocaleDateString('zh-CN', { 
        month: 'long', 
        day: 'numeric',
        weekday: 'long'
      });
    },
    
    checkScreenSize() {
      this.isMobile = window.innerWidth <= 768;
      
      if (!this.isMobile) {
        this.showConversationsPanel = true;
      }
    },
    
    viewCustomerInfo() {
      if (this.activeConversation) {
        this.router.push(`/admin/customer/${this.activeConversation.id}`);
      }
    }
  }
};
</script>

<style scoped>
/* 基础样式 */
.app-container {
  display: flex;
  height: 100vh;
  max-width: 1400px;
  margin: 0 auto;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

/* 左侧会话列表 */
.conversations-panel {
  width: 320px;
  background-color: #fff;
  border-right: 1px solid #e5e7eb;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  transition: transform 0.3s ease;
}

.panel-header {
  padding: 16px;
  border-bottom: 1px solid #e5e7eb;
}

.panel-title {
  font-size: 18px;
  font-weight: 600;
  color: #1a1a1a;
}

.search-bar {
  margin-top: 12px;
  position: relative;
}

.search-input {
  width: 100%;
  padding: 8px 16px 8px 36px;
  border-radius: 20px;
  border: 1px solid #e5e7eb;
  background-color: #f5f5f5;
  font-size: 14px;
  outline: none;
  transition: all 0.2s;
}

.search-input:focus {
  background-color: #fff;
  border-color: #d1d5db;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.search-icon {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  color: #9ca3af;
}

.conversations-list {
  flex: 1;
  overflow-y: auto;
}

.conversation-item {
  padding: 12px 16px;
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  transition: background-color 0.2s;
  border-bottom: 1px solid #f3f4f6;
}

.conversation-item:hover {
  background-color: #f9fafb;
}

.conversation-item.active {
  background-color: #eff6ff;
  border-left: 3px solid #2563eb;
}

.user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background-color: #dbeafe;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #2563eb;
  font-size: 18px;
  flex-shrink: 0;
}

.online-indicator {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background-color: #10b981;
  position: absolute;
  bottom: 0;
  right: 0;
  border: 2px solid white;
}

.avatar-container {
  position: relative;
}

.conversation-info {
  flex: 1;
  min-width: 0;
}

.user-name {
  font-weight: 500;
  font-size: 15px;
  margin-bottom: 2px;
  color: #111827;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.last-message {
  font-size: 13px;
  color: #6b7280;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.conversation-meta {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}

.message-time {
  font-size: 12px;
  color: #9ca3af;
}

.unread-count {
  background-color: #2563eb;
  color: white;
  font-size: 11px;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* 右侧聊天区域 */
.chat-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  background-color: #f9fafb;
}

.chat-header {
  padding: 16px;
  background-color: #fff;
  border-bottom: 1px solid #e5e7eb;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.current-chat-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.current-user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background-color: #dbeafe;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #2563eb;
  font-size: 18px;
}

.current-user-details {
  display: flex;
  flex-direction: column;
}

.current-user-name {
  font-weight: 500;
  font-size: 16px;
}

.user-status {
  font-size: 13px;
  color: #10b981;
}

.chat-actions {
  display: flex;
  gap: 8px;
}

.action-btn {
  background: none;
  border: none;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #6b7280;
  cursor: pointer;
  transition: all 0.2s;
}

.action-btn:hover {
  background-color: #f3f4f6;
  color: #111827;
}

.chat-messages {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.date-separator {
  align-self: center;
  background-color: #e5e7eb;
  color: #6b7280;
  font-size: 12px;
  padding: 4px 12px;
  border-radius: 12px;
  margin: 8px 0;
}

.message-item {
  display: flex;
  align-items: flex-start;
  max-width: 80%;
}

.message-item.received {
  align-self: flex-start;
}

.message-item.sent {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 10px;
  flex-shrink: 0;
}

.received .message-avatar {
  background-color: #dbeafe;
  color: #2563eb;
}

.sent .message-avatar {
  background-color: #dcfce7;
  color: #166534;
}

.message-content {
  max-width: calc(100% - 56px);
}

.message-meta {
  font-size: 12px;
  margin-bottom: 4px;
}

.received .message-meta {
  color: #6b7280;
  padding-left: 10px;
}

.sent .message-meta {
  color: #6b7280;
  text-align: right;
  padding-right: 10px;
}

.message-bubble {
  padding: 10px 14px;
  border-radius: 18px;
  line-height: 1.4;
  position: relative;
  word-wrap: break-word;
}

.received .message-bubble {
  background-color: #fff;
  border-top-left-radius: 4px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.sent .message-bubble {
  background-color: #10b981;
  color: white;
  border-top-right-radius: 4px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

/* 正在输入提示 */
.typing-indicator {
  display: flex;
  gap: 4px;
  padding: 10px 14px;
  align-items: center;
  justify-content: center;
  background-color: #fff;
  border-radius: 18px;
  border-top-left-radius: 4px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.typing-dot {
  width: 8px;
  height: 8px;
  background-color: #666;
  border-radius: 50%;
  animation: bounce 1.4s infinite ease-in-out both;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-5px); }
}

/* 输入区域 */
.chat-input-area {
  padding: 16px;
  background-color: #fff;
  border-top: 1px solid #e5e7eb;
  display: flex;
  gap: 10px;
  align-items: center;
}

.message-input {
  flex: 1;
  border: 1px solid #e5e7eb;
  border-radius: 24px;
  padding: 12px 16px;
  font-size: 14px;
  outline: none;
  resize: none;
  min-height: 48px;
  max-height: 120px;
  transition: all 0.2s;
}

.message-input:focus {
  border-color: #93c5fd;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.1);
}

.send-button {
  background-color: #10b981;
  color: white;
  border: none;
  border-radius: 50%;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background-color 0.2s;
}

.send-button:hover:not(:disabled) {
  background-color: #059669;
}

.send-button:disabled {
  background-color: #a7f3d0;
  cursor: not-allowed;
}

/* 空状态 */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 20px;
  color: #6b7280;
}

.conversations-list .empty-state {
  height: 100%;
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 16px;
  opacity: 0.5;
}

.empty-text, .empty-title {
  font-size: 16px;
  margin-bottom: 8px;
}

.empty-subtitle {
  font-size: 14px;
  text-align: center;
  max-width: 400px;
}

/* 图标样式 */
.icon-search::before { content: "🔍"; }
.icon-info::before { content: "ℹ️"; }
.icon-more::before { content: "⋮"; }
.icon-send::before { content: "→"; }
.icon-user::before { content: "👤"; }
.icon-admin::before { content: "👨‍💼"; }

/* 响应式设计 */
@media (max-width: 768px) {
  .conversations-panel {
    position: absolute;
    height: 100%;
    z-index: 10;
    transform: translateX(-100%);
  }
  
  .conversations-panel.active {
    transform: translateX(0);
  }
  
  .back-btn {
    display: block !important;
  }
}

.back-btn {
  display: none;
  background: none;
  border: none;
  color: #6b7280;
  cursor: pointer;
  margin-right: 8px;
}
</style>

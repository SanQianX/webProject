import { createApp } from 'vue'
import App from './App.vue'
import { createRouter, createWebHistory } from 'vue-router'
import './main.css';
// 导入所有组件
import Login from './components/Login.vue'
import AdminPage from './components/AdminPage.vue'
import HomePage from './components/HomePage.vue'
import UserCenter from './components/UserCenter.vue'
import ChatPage from './components/ChatPage.vue'
import OrderChat from './components/OrderChat.vue';
import OrderImage from './components/OrderImage.vue';
import HardDriveRecovery from './components/HardDriveRecovery.vue';
import EngineerContact from './components/EngineerContact.vue';
import MemoryCardRecovery from './components/MemoryCardRecovery.vue';
import FaqPage from './components/FaqPage.vue';
import TermsPage from './components/TermsPage.vue';
import PrivacyPage from './components/PrivacyPage.vue';
import Chat from './components/Chat.vue';

// 注意：确保路径正确，建议使用绝对路径（以防相对路径错误）
// 导入管理员聊天页面组件
import AdminChatPage from './components/AdminChatPage.vue'

import 'font-awesome/css/font-awesome.min.css'

// 路由配置
const routes = [
  { path: '/', component: Login },
  { path: '/user', component: HomePage },
  { path: '/admin', component: AdminPage },
  { 
    path: '/user-center', 
    component: UserCenter,
    name: 'UserCenter'
  },
  {path:'/order-chat', 
    component: OrderChat, 
    name: 'OrderChat'
  },
  {path:'/order-image',
   component: OrderImage, 
   name: 'OrderImage'
  },
   {path:'/hard-drive-recovery', 
    component: HardDriveRecovery, 
    name: 'HardDriveRecovery'
  },
  {path:'/memory-card-recovery', 
    component: MemoryCardRecovery, 
    name: 'MemoryCardRecovery'
  },
  {path:'/engineer-contact',
   component: EngineerContact, 
   name: 'EngineerContact'
  },
  {path:'/faq',
   component: FaqPage, 
   name: 'FaqPage'
  },
  {path:'/chat', 
    component: Chat, 
    name: 'Chat'
  },
  {path:'/terms', 
    component: TermsPage, 
    name: 'TermsPage'
  },
  {path:'/privacy',
   component: PrivacyPage, 
   name: 'PrivacyPage'
  },
  { 
    path: '/chat/:serviceType', 
    component: ChatPage,
    name: 'ChatPage',
    props: true 
  },
  // 添加管理员聊天页面路由
  {
    path: '/admin/chat',
    component: AdminChatPage,
    name: 'AdminChat',
    props: route => ({
      targetId: route.query.targetId,
      targetType: route.query.targetType
    })
  }
]

// 创建路由实例
const router = createRouter({
  history: createWebHistory(),
  routes
})

// 调试用：打印所有路由路径
console.log('已配置的路由路径:', routes.map(route => route.path))

// 创建并挂载应用
const app = createApp(App)
app.use(router)
app.mount('#app')

// 路由就绪后输出信息
router.isReady().then(() => {
  console.log('路由系统初始化完成')
})

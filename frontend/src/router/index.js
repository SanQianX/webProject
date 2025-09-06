import { createRouter, createWebHistory } from 'vue-router'

// 确保组件路径正确，建议使用绝对路径
import UserCenter from '@/components/UserCenter.vue'
import ChatPage from '@/components/ChatPage.vue'
import AdminPage from '@/views/AdminPage.vue'  // 统一使用@符号路径
import AdminChatPage from '@/views/AdminChatPage.vue'
import OrderChat from '@/components/OrderChat.vue'
import OrderImage from '@/components/OrderImage.vue'

// 定义路由规则
const routes = [
  {
    path: '/',
    redirect: '/admin'  // 添加默认路由重定向
  },
  {
    path: '/user-center',
    name: 'UserCenter',
    component: UserCenter
  },
  {
    path: '/chat/:serviceType',
    name: 'ChatPage',
    component: ChatPage,
    props: true
  },
  {
    path: '/admin',
    name: 'Admin',
    component: AdminPage
  },
  {
    path: '/admin/chat',  // 确保此路径没有拼写错误
    name: 'AdminChat',
    component: AdminChatPage,
    props: route => ({
      targetId: route.query.targetId,
      targetType: route.query.targetType
    })
  },
  { path: '/order-chat', 
    name: 'OrderChat', 
    component: OrderChat ,
    props: true
  },
  {
    path: '/order-image',
    name: 'OrderImage',
    component: OrderImage,
    props: true
  }
]

// 创建路由实例
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),  // 使用环境变量的基础路径
  routes
})

// 导出路由实例
export default router
    
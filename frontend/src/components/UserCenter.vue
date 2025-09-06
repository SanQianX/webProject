<template>
  <div class="min-h-screen flex flex-col bg-gray-100 font-sans text-gray-700">
    <!-- 顶部导航栏 -->
    <header class="bg-white border-b border-gray-200 sticky top-0 z-10">
      <div class="max-w-6xl mx-auto px-4 py-3 flex justify-between items-center">
        <h1 class="text-xl font-bold text-gray-700">我的</h1>
        <div class="flex items-center gap-4">
          <button 
            class="text-gray-500 hover:text-primary transition-colors"
            @click="handleNotificationClick"
          >
            <i class="fa fa-bell-o text-lg"></i>
          </button>
          <button 
            class="text-gray-500 hover:text-primary transition-colors"
            @click="handleSettingClick"
          >
            <i class="fa fa-cog text-lg"></i>
          </button>
        </div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="flex-1 py-6 px-4">
      <div class="max-w-6xl mx-auto">
        <!-- 用户信息卡片 -->
        <div class="bg-white rounded-xl p-5 mb-6 card-shadow flex items-center justify-between">
          <div class="flex items-center gap-4">
            <!-- 用户头像 -->
            <div class="w-16 h-16 rounded-full bg-primary/10 flex items-center justify-center text-primary text-2xl">
              <i class="fa fa-user" v-if="!userAvatar"></i>
              <img 
                v-else 
                :src="userAvatar" 
                alt="用户头像" 
                class="w-full h-full rounded-full object-cover"
              >
            </div>
            <!-- 用户信息 -->
            <div>
              <h2 class="text-lg font-semibold text-gray-700">{{ userName }}</h2>
              <p class="text-sm text-gray-400 mt-1">会员等级：{{ userLevel }}</p>
              <div class="flex items-center mt-2 text-warning text-sm">
                <i class="fa fa-star mr-1"></i>
                <span>剩余积分：{{ userPoints }}</span>
              </div>
            </div>
          </div>
          <!-- 编辑按钮 -->
          <button 
            class="text-primary text-sm border border-primary/30 rounded-full px-3 py-1 hover:bg-primary/5 transition-colors"
            @click="handleEditProfile"
          >
            编辑资料
          </button>
        </div>

        <!-- 功能列表区域 -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <!-- 我的订单 -->
          <div 
            class="bg-white rounded-xl p-5 card-shadow list-hover cursor-pointer"
            @click="$router.push('/my-orders')"
          >
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center text-primary">
                  <i class="fa fa-list-alt"></i>
                </div>
                <div>
                  <h3 class="font-medium text-gray-700">我的订单</h3>
                  <p class="text-xs text-gray-400 mt-0.5">查看所有订单状态</p>
                </div>
              </div>
              <i class="fa fa-angle-right text-gray-300"></i>
            </div>
            <!-- 订单状态标签 -->
            <div class="flex gap-2 mt-4 text-xs">
              <span class="px-2 py-1 bg-gray-100 rounded text-gray-500">待付款</span>
              <span class="px-2 py-1 bg-gray-100 rounded text-gray-500">待发货</span>
              <span class="px-2 py-1 bg-gray-100 rounded text-gray-500">待收货</span>
              <span class="px-2 py-1 bg-gray-100 rounded text-gray-500">待评价</span>
            </div>
          </div>

          <!-- 我的积分 -->
          <div 
            class="bg-white rounded-xl p-5 card-shadow list-hover cursor-pointer"
            @click="$router.push('/my-points')"
          >
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-lg bg-warning/10 flex items-center justify-center text-warning">
                  <i class="fa fa-diamond"></i>
                </div>
                <div>
                  <h3 class="font-medium text-gray-700">我的积分</h3>
                  <p class="text-xs text-gray-400 mt-0.5">积分明细与使用记录</p>
                </div>
              </div>
              <div class="text-right">
                <span class="font-bold text-warning">{{ userPoints }}</span>
                <i class="fa fa-angle-right text-gray-300 ml-2"></i>
              </div>
            </div>
          </div>

          <!-- 售后反馈 -->
          <div 
            class="bg-white rounded-xl p-5 card-shadow list-hover cursor-pointer"
            @click="$router.push('/after-sales')"
          >
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-lg bg-gray-100 flex items-center justify-center text-gray-500">
                  <i class="fa fa-commenting-o"></i>
                </div>
                <div>
                  <h3 class="font-medium text-gray-700">售后反馈</h3>
                  <p class="text-xs text-gray-400 mt-0.5">提交问题与售后需求</p>
                </div>
              </div>
              <i class="fa fa-angle-right text-gray-300"></i>
            </div>
          </div>
        </div>

        <!-- 帮助与客服区域 -->
        <div class="bg-white rounded-xl p-5 card-shadow">
          <h3 class="font-medium text-gray-700 mb-4">帮助与客服</h3>
          <div class="grid grid-cols-2 gap-4">
            <button 
              class="flex items-center gap-2 text-gray-600 hover:text-primary transition-colors"
              @click="$router.push('/faq')"
            >
              <i class="fa fa-question-circle text-gray-400"></i>
              <span>常见问题</span>
            </button>
            <button 
              class="flex items-center gap-2 text-gray-600 hover:text-primary transition-colors"
              @click="$router.push('/chat')"
            >
              <i class="fa fa-phone text-gray-400"></i>
              <span>联系客服</span>
            </button>
            <button 
              class="flex items-center gap-2 text-gray-600 hover:text-primary transition-colors"
              @click="$router.push('/terms')"
            >
              <i class="fa fa-file-text-o text-gray-400"></i>
              <span>服务条款</span>
            </button>
            <button 
              class="flex items-center gap-2 text-gray-600 hover:text-primary transition-colors"
              @click="$router.push('/privacy')"
            >
              <i class="fa fa-shield text-gray-400"></i>
              <span>隐私政策</span>
            </button>
          </div>
        </div>
      </div>
    </main>

    <!-- 底部导航栏（与其他页面保持一致） -->
    <footer class="bg-white border-t border-gray-200 py-2 mt-auto">
      <div class="max-w-6xl mx-auto">
        <div class="flex justify-around">
          <!-- 首页按钮 -->
          <button 
            class="flex flex-col items-center text-sm font-medium transition-colors"
            :class="activeTab === 'home' ? 'text-primary' : 'text-gray-500 hover:text-primary'"
            @click="handleNav('home')"
          >
            <i class="fa fa-home text-lg mb-1"></i>
            <span>首页</span>
          </button>
          <!-- 客服按钮 -->
          <button 
            class="flex flex-col items-center text-sm font-medium transition-colors"
            :class="activeTab === 'service' ? 'text-primary' : 'text-gray-500 hover:text-primary'"
            @click="handleNav('service')"
          >
            <i class="fa fa-comments text-lg mb-1"></i>
            <span>客服</span>
          </button>
          <!-- 我的按钮（当前页面，高亮） -->
          <button 
            class="flex flex-col items-center text-sm font-medium transition-colors"
            :class="activeTab === 'mine' ? 'text-primary' : 'text-gray-500 hover:text-primary'"
            @click="handleNav('mine')"
          >
            <i class="fa fa-user text-lg mb-1"></i>
            <span>我的</span>
          </button>
        </div>
      </div>
    </footer>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';

// 移除不存在的 ../api/user.js 引入，改用本地模拟数据
export default {
  name: 'UserCenter',
  setup() {
    const router = useRouter();
    
    // 用户状态数据（本地模拟，后续可替换为真实API数据）
    const userName = ref('李先生');
    const userAvatar = ref('https://picsum.photos/id/64/200/200'); // 占位头像URL
    const userLevel = ref('普通会员');
    const userPoints = ref(128);
    const activeTab = ref('mine'); // 当前活跃导航项

    // 页面挂载时初始化数据（替换原API请求逻辑）
    onMounted(() => {
      // 从本地存储读取用户信息（模拟登录后的数据）
      const savedUserInfo = localStorage.getItem('userInfo');
      if (savedUserInfo) {
        const userInfo = JSON.parse(savedUserInfo);
        userName.value = userInfo.nickname || '李先生';
        userAvatar.value = userInfo.avatar || 'https://picsum.photos/id/64/200/200';
        userLevel.value = userInfo.memberLevel || '普通会员';
        userPoints.value = userInfo.points || 128;
      }

      // 恢复导航状态
      const savedTab = localStorage.getItem('activeNavItem');
      if (savedTab) activeTab.value = savedTab;
    });

    // 通知图标点击事件
    const handleNotificationClick = () => {
      router.push('/notifications');
    };

    // 设置图标点击事件
    const handleSettingClick = () => {
      router.push('/settings');
    };

    // 编辑资料点击事件
    const handleEditProfile = () => {
      router.push('/edit-profile');
    };

    // 积分充值快捷点击
    const handleRecharge = (amount) => {
      router.push({
        path: '/recharge-points',
        query: { amount }
      });
    };

    // 底部导航切换
    const handleNav = (tab) => {
      activeTab.value = tab;
      localStorage.setItem('activeNavItem', tab);
      
      // 导航路由映射（与之前保持一致，确保首页跳转至 /user）
      const routeMap = {
        home: '/user',       // 首页路由（对应 localhost/user）
        service: '/chat/人工客服咨询',    // 客服路由（对应 localhost/chat）
        mine: '/user-center' // 当前页面路由
      };
      
      // 避免重复跳转
      if (router.currentRoute.value.path !== routeMap[tab]) {
        router.push(routeMap[tab]);
      }
    };

    return {
      userName,
      userAvatar,
      userLevel,
      userPoints,
      activeTab,
      handleNotificationClick,
      handleSettingClick,
      handleEditProfile,
      handleRecharge,
      handleNav
    };
  }
};
</script>

<style scoped>
/* 引入外部资源 */
@import url('https://cdn.jsdelivr.net/npm/font-awesome@4.7.0/css/font-awesome.min.css');
@import url('https://cdn.tailwindcss.com');

/* Tailwind 基础配置 */
@tailwind base;
@tailwind components;
@tailwind utilities;

/* 自定义工具类 */
@layer utilities {
  .content-auto {
    content-visibility: auto;
  }
  .card-shadow {
    box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.08);
  }
  .list-hover {
    @apply transition-all duration-200 hover:bg-gray-100 hover:shadow-sm;
  }
}

/* 自定义主题色 */
:root {
  --color-primary: #165DFF;    /* 主蓝色 */
  --color-secondary: #36CFC9;  /* 辅助青色 */
  --color-warning: #FAAD14;    /* 积分橙色 */
  --color-danger: #FF4D4F;     /* 退款红色 */
  --color-gray-100: #F5F7FA;
  --color-gray-200: #E5E6EB;
  --color-gray-300: #C9CDD4;
  --color-gray-400: #86909C;
  --color-gray-500: #4E5969;
  --color-gray-600: #272E3B;
  --color-gray-700: #1D2129;
}

/* 主题色适配Tailwind语法 */
@layer base {
  .text-primary {
    color: var(--color-primary);
  }
  .text-secondary {
    color: var(--color-secondary);
  }
  .text-warning {
    color: var(--color-warning);
  }
  .text-danger {
    color: var(--color-danger);
  }
  .bg-primary\/10 {
    background-color: rgba(22, 93, 255, 0.1);
  }
  .bg-secondary\/10 {
    background-color: rgba(54, 207, 201, 0.1);
  }
  .bg-warning\/10 {
    background-color: rgba(250, 173, 20, 0.1);
  }
  .bg-danger\/10 {
    background-color: rgba(255, 77, 79, 0.1);
  }
  .bg-primary\/5 {
    background-color: rgba(22, 93, 255, 0.05);
  }
  .bg-secondary\/20 {
    background-color: rgba(54, 207, 201, 0.2);
  }
}
</style>

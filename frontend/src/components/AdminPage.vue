<template>
  <div class="admin-container">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="header-content">
        <div class="logo">
          <div class="logo-icon">
            <i class="fa fa-shield"></i>
          </div>
          <h1 class="system-title">管理员中心</h1>
        </div>
        
        <!-- 管理员信息与下拉菜单 -->
        <div class="admin-info">
          <button class="admin-menu-btn" @click="toggleMenuVisible = !toggleMenuVisible">
            <span class="admin-name">{{ currentAdmin.name }}</span>
            <div class="admin-avatar">
              <i class="fa fa-user"></i>
            </div>
            <i class="fa fa-angle-down" :class="{ 'rotate-180': toggleMenuVisible }"></i>
          </button>
          
          <!-- 下拉菜单 -->
          <div class="admin-dropdown" v-if="toggleMenuVisible">
            <a href="#" class="dropdown-item">
              <i class="fa fa-user-circle-o"></i>
              <span>个人信息</span>
            </a>
            <a href="#" class="dropdown-item">
              <i class="fa fa-cog"></i>
              <span>设置</span>
            </a>
            <div class="dropdown-divider"></div>
            <a href="/" class="dropdown-item logout" @click.prevent="handleLogout">
              <i class="fa fa-sign-out"></i>
              <span>退出登录</span>
            </a>
          </div>
        </div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="main-content">
      <!-- 标签页 -->
      <div class="tab-container">
        <div class="tab-buttons">
          <button :class="{active: activeTab==='admins'}" @click="activeTab='admins'">管理员列表</button>
          <button :class="{active: activeTab==='users'}" @click="activeTab='users'">用户列表</button>
        </div>

        <!-- 管理员列表 -->
        <div v-if="activeTab==='admins'">
          <table class="data-table">
            <thead>
              <tr><th>管理员名称</th><th>账户状态</th><th>最后登录</th><th>操作</th></tr>
            </thead>
            <tbody>
              <tr v-for="admin in admins" :key="admin.id">
                <td>{{ admin.username }}</td>
                <td>{{ admin.status==='online'?'在线':'离线' }}</td>
                <td>{{ admin.lastLogin }}</td>
                <td>
                  <button @click="openChat(admin,'admin')">沟通</button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- 用户列表 -->
        <div v-if="activeTab==='users'">
          <table class="data-table">
            <thead>
              <tr><th>用户名</th><th>状态</th><th>注册时间</th><th>操作</th></tr>
            </thead>
            <tbody>
              <tr v-for="user in users" :key="user.id">
                <td>{{ user.username }}</td>
                <td>{{ user.status==='online'?'在线':'离线' }}</td>
                <td>{{ user.registerTime }}</td>
                <td>
                  <button @click="openChat(user,'user')">沟通</button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </main>

  </div>
</template>

<script>
import axios from "axios";
import { useRouter } from 'vue-router';

export default {
  name: "AdminPage",
  setup() {
    const router = useRouter();
    return { router };
  },
  data() {
    return {
      currentAdmin: { 
        id: 1, 
        name: "王管理员", 
        email: "admin@example.com" 
      },
      toggleMenuVisible: false,
      activeTab: "admins", // 切换管理员/用户列表标签
      currentPage: 1, // 分页页码
      admins: [], // 管理员列表数据
      users: [], // 普通用户列表数据
      showCreateModal: false, // 创建管理员弹窗开关
      newAdmin: { 
        name: "", 
        email: "", 
        password: "", 
        confirmPassword: "" 
      },
      // 关键：统一API基础路径（通过Nginx代理，无8000端口）
      baseApi: "/api"
    };
  },
  computed: {
    // 管理员列表分页总数（每页10条）
    totalPages() {
      return Math.ceil(this.admins.length / 10);
    },
    // 普通用户列表分页总数（每页10条）
    totalUserPages() {
      return Math.ceil(this.users.length / 10);
    },
    // 分页后的管理员数据（当前页展示）
    paginatedAdmins() {
      const start = (this.currentPage - 1) * 10;
      const end = start + 10;
      return this.admins.slice(start, end);
    },
    // 分页后的用户数据（当前页展示）
    paginatedUsers() {
      const start = (this.currentPage - 1) * 10;
      const end = start + 10;
      return this.users.slice(start, end);
    }
  },
  created() {
    // 页面创建时加载数据（使用修改后的代理路径）
    this.loadAdmins();
    this.loadUsers();
    // 实际项目：从localStorage获取当前管理员信息（替换硬编码）
    this.loadCurrentAdmin();
  },
  methods: {
    // 从localStorage加载当前管理员信息（实际登录后存储）
    loadCurrentAdmin() {
      const storedAdmin = localStorage.getItem("currentAdmin");
      if (storedAdmin) {
        this.currentAdmin = JSON.parse(storedAdmin);
      }
    },

    // 退出登录：清除本地状态并跳转登录页
    handleLogout() {
      localStorage.removeItem("token"); // 清除登录token
      localStorage.removeItem("currentAdmin"); // 清除管理员信息
      this.$router.push('/'); // 跳转到登录页
      this.toggleMenuVisible = false;
    },

    // 加载管理员列表（修改：使用/api前缀代理）
    async loadAdmins() {
      try {
        // 原路径：http://localhost:8000/api/admins
        // 新路径：http://localhost/api/admins（通过Nginx转发）
        const res = await axios.get(`${this.baseApi}/admins`);
        this.admins = res.data;
        console.log("管理员列表加载成功，共", this.admins.length, "条");
      } catch (err) {
        console.error("获取管理员列表失败：", err);
        alert("获取管理员列表失败，请重试");
      }
    },

    // 加载普通用户列表（修改：使用/api前缀代理）
    async loadUsers() {
      try {
        // 原路径：http://localhost:8000/api/users
        // 新路径：http://localhost/api/users（通过Nginx转发）
        const res = await axios.get(`${this.baseApi}/users`);
        this.users = res.data;
        console.log("普通用户列表加载成功，共", this.users.length, "条");
      } catch (err) {
        console.error("获取用户列表失败：", err);
        alert("获取用户列表失败，请重试");
      }
    },

    // 创建管理员（补充：真实调用后端API，非前端模拟）
    async createAdmin() {
      // 1. 前端表单校验
      if (!this.newAdmin.name || !this.newAdmin.email || !this.newAdmin.password) {
        alert("请填写完整的管理员信息");
        return;
      }
      if (this.newAdmin.password !== this.newAdmin.confirmPassword) {
        alert("两次输入的密码不一致");
        return;
      }

      try {
        // 2. 调用后端创建管理员接口（使用/api前缀代理）
        await axios.post(
          `${this.baseApi}/admins`, // 后端创建管理员接口路径（需与后端一致）
          new URLSearchParams({
            username: this.newAdmin.name, // 假设后端接收username参数（与后端字段匹配）
            email: this.newAdmin.email,
            password: this.newAdmin.password
          }),
          {
            headers: { "Content-Type": "application/x-www-form-urlencoded" } // 表单格式（与后端匹配）
          }
        );

        // 3. 创建成功后的处理
        alert("管理员创建成功！");
        this.showCreateModal = false; // 关闭弹窗
        // 重置表单
        this.newAdmin = { name: "", email: "", password: "", confirmPassword: "" };
        this.loadAdmins(); // 刷新管理员列表
      } catch (err) {
        // 4. 错误处理（后端返回的具体错误信息）
        const errorMsg = err.response?.data?.detail || "创建管理员失败，请重试";
        console.error("创建管理员失败：", err);
        alert(errorMsg);
      }
    },

    // 切换分页页码
    changePage(page) {
      if (page < 1 || page > (this.activeTab === "admins" ? this.totalPages : this.totalUserPages)) {
        return; // 防止页码超出范围
      }
      this.currentPage = page;
    },

    // 跳转到管理员聊天页面（传递目标用户ID）
    openChat(target, type) {
      if (!target?.id) {
        alert("请选择有效的聊天对象");
        return;
      }
      // 跳转到聊天页，并携带查询参数（目标ID和类型）
      this.$router.push({
        path: '/admin/chat', // 确保路由配置中存在该路径
        query: {
          targetId: target.id,
          targetType: type // 区分用户类型（如"user"/"admin"）
        }
      });
    }
  }
};
</script>


<style scoped>
/* 保持原有样式不变 */
.admin-container {
  font-family: "Arial", sans-serif;
  background-color: #f5f5f5;
  min-height: 100vh;
}

/* 顶部导航栏 */
.header {
  background-color: #1f2937;
  color: white;
  padding: 0 20px;
  height: 60px;
  display: flex;
  align-items: center;
}

.header-content {
  display: flex;
  justify-content: space-between;
  width: 100%;
  align-items: center;
}

.logo {
  display: flex;
  align-items: center;
}

.logo-icon {
  margin-right: 10px;
}

.system-title {
  font-size: 20px;
  font-weight: bold;
}

.admin-info {
  position: relative;
}

.admin-menu-btn {
  background: none;
  border: none;
  color: white;
  cursor: pointer;
  display: flex;
  align-items: center;
}

.admin-avatar {
  margin: 0 5px;
}

.admin-dropdown {
  position: absolute;
  top: 40px;
  right: 0;
  background-color: white;
  color: #333;
  border: 1px solid #ddd;
  border-radius: 5px;
  width: 150px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.15);
}

.dropdown-item {
  display: flex;
  align-items: center;
  padding: 8px 12px;
  cursor: pointer;
  text-decoration: none;
  color: #333;
}

.dropdown-item:hover {
  background-color: #f0f0f0;
}

.dropdown-divider {
  height: 1px;
  background-color: #ddd;
  margin: 5px 0;
}

/* 主内容区 */
.main-content {
  padding: 20px;
}

.tab-container {
  background-color: white;
  border-radius: 5px;
  padding: 20px;
}

.tab-buttons {
  margin-bottom: 15px;
}

.tab-buttons button {
  padding: 8px 15px;
  margin-right: 10px;
  border: none;
  cursor: pointer;
  background-color: #e5e7eb;
  border-radius: 5px;
}

.tab-buttons button.active {
  background-color: #2563eb;
  color: white;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th,
.data-table td {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}

.data-table th {
  background-color: #f3f4f6;
}

/* 按钮样式 */
button {
  background-color: #2563eb;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.2s;
}

button:hover {
  background-color: #1d4ed8;
}

/* 图标旋转动画 */
.rotate-180 {
  transform: rotate(180deg);
  transition: transform 0.2s;
}
</style>

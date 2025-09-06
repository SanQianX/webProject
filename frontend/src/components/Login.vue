<template>
  <div class="login-page">
    <!-- 容器增加最大宽度限制，避免PC端过宽 -->
    <div class="login-container">
      <div class="login-card">
        <!-- 登录标题：响应式调整间距和大小 -->
        <div class="login-header">
          <div class="avatar">
            <i class="fa fa-user-circle-o"></i>
          </div>
          <h2>{{ isRegister ? '注册账号' : '账号登录' }}</h2>
          <p>{{ isRegister ? '创建新账号' : '请输入账号信息以继续' }}</p>
        </div>

        <!-- 登录/注册表单：优化输入体验 -->
        <form @submit.prevent="isRegister ? register() : submit()" class="login-form">
          <div class="form-group">
            <label for="username">用户名</label>
            <div class="input-wrapper">
              <i class="fa fa-user"></i>
              <input 
                type="text" 
                id="username" 
                v-model="username" 
                placeholder="请输入用户名" 
                required
                :style="{ fontSize: '16px' }"
              >
            </div>
          </div>

          <div class="form-group">
            <label for="password">密码</label>
            <div class="input-wrapper">
              <i class="fa fa-lock"></i>
              <input 
                :type="showPassword ? 'text' : 'password'" 
                id="password" 
                v-model="password" 
                placeholder="请输入密码" 
                required
                :style="{ fontSize: '16px' }"
              >
              <button type="button" @click="togglePassword" class="toggle-pwd">
                <i :class="showPassword ? 'fa fa-eye-slash' : 'fa fa-eye'"></i>
              </button>
            </div>
          </div>

          <!-- 角色选择：仅登录时显示 -->
          <div class="form-group" v-if="!isRegister">
            <label>用户角色</label>
            <div class="role-selector">
              <label 
                class="role-option"
                :class="role === 'user' ? 'active' : ''"
                @click="role = 'user'"
              >
                <input type="radio" name="role" value="user" v-model="role" class="sr-only">
                <i class="fa fa-user-o"></i>
                <span>普通用户</span>
                <i class="fa fa-check check-icon" :class="role === 'user' ? '' : 'hidden'"></i>
              </label>
              
              <label 
                class="role-option"
                :class="role === 'admin' ? 'active' : ''"
                @click="role = 'admin'"
              >
                <input type="radio" name="role" value="admin" v-model="role" class="sr-only">
                <i class="fa fa-shield"></i>
                <span>管理员</span>
                <i class="fa fa-check check-icon" :class="role === 'admin' ? '' : 'hidden'"></i>
              </label>
            </div>
          </div>

          <!-- 提交按钮 -->
          <button type="submit" class="login-btn" :disabled="isLoading">
            <span v-if="!isLoading">{{ isRegister ? '注册' : '登录' }}</span>
            <span v-if="isLoading">{{ isRegister ? '注册中...' : '登录中...' }}</span>
            <i class="fa fa-arrow-right"></i>
          </button>
        </form>

        <!-- 切换登录/注册 -->
        <div class="form-links">
          <a href="#" @click.prevent="isRegister = !isRegister" class="toggle-link">
            {{ isRegister ? '已有账号? 登录' : '没有账号? 注册' }}
          </a>
        </div>

        <!-- 登录/注册提示 -->
        <div v-if="msg" class="login-message">
          {{ msg }}
        </div>
      </div>

      <!-- 页脚 -->
      <div class="login-footer">
        <p>&copy; 2024 系统名称. 保留所有权利.</p>
      </div>
    </div>
  </div>
</template>

<script>
import { registerUser, loginUser, loginAdmin } from "@/api/index.js";

export default {
  data() {
    return {
      username: "",
      password: "",
      role: "user", // 默认普通用户登录
      msg: "", // 提示信息
      isRegister: false, // 切换登录/注册状态
      isLoading: false, // 加载状态
      showPassword: false // 密码显示/隐藏切换
    };
  },
  methods: {
    // 密码显示/隐藏切换
    togglePassword() {
      this.showPassword = !this.showPassword;
    },

    // 登录逻辑（区分普通用户/管理员）
    async submit() {
      this.isLoading = true;
      try {
        let res;
        if (this.role === "user") {
          res = await loginUser({
            username: this.username,
            password: this.password
          });
        } else {
          res = await loginAdmin({
            username: this.username,
            password: this.password
          });
        }

        // 登录成功：存储token和用户信息
        localStorage.setItem("token", res.data.access_token);
        localStorage.setItem("role", res.data.role);
        if (res.data.role === "user") {
          localStorage.setItem("userId", res.data.user_id);
          console.log("用户ID:", res.data.user_id);
          this.$router.push("/user");
        } else {
          this.$router.push("/admin");
        }
      } catch (err) {
        this.msg = err.response?.data?.detail || "登录失败，请检查账号密码";
      } finally {
        this.isLoading = false;
      }
    },

    // 注册逻辑
    async register() {
      this.isLoading = true;
      try {
        const res = await registerUser({
          username: this.username,
          password: this.password
        });

        this.msg = res.data.msg || "注册成功！请切换到登录页登录";
      } catch (err) {
        this.msg = err.response?.data?.detail || "注册失败，请重试";
      } finally {
        this.isLoading = false;
        this.isRegister = false;
      }
    }
  }
};
</script>

<style scoped>
/* 基础布局：增加viewport适配 */
@viewport {
  width: device-width;
  initial-scale: 1.0;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  /* 禁止文本选中（避免触摸时误触发） */
  -webkit-user-select: none;
  user-select: none;
}

/* 输入框文本允许选中 */
input {
  -webkit-user-select: text;
  user-select: text;
}

.login-page {
  font-family: 'Inter', system-ui, sans-serif;
  background-color: #f9fafb;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px; /* 手机端增加内边距 */
  overflow-x: hidden; /* 禁止横向滚动 */
}

/* 容器：响应式宽度控制 */
.login-container {
  width: 100%;
  max-width: 480px; /* PC端最大宽度 */
  padding: 16px;
}

/* 登录卡片样式 */
.login-card {
  background-color: #ffffff;
  border-radius: 20px;
  padding: 40px 32px;
  box-shadow: 0 10px 30px -5px rgba(22, 93, 255, 0.1);
  transition: all 0.5s ease;
}

/* 标题区域样式 */
.login-header {
  text-align: center;
  margin-bottom: 32px;
}

.avatar {
  width: 64px;
  height: 64px;
  background-color: rgba(22, 93, 255, 0.1);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px;
}

.avatar i {
  font-size: 36px;
  color: #165DFF;
}

.login-header h2 {
  font-size: 22px;
  font-weight: 700;
  color: #1D2129;
  margin-bottom: 8px;
}

.login-header p {
  font-size: 14px;
  color: #666666;
}

/* 表单样式 */
.login-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  font-size: 14px;
  font-weight: 500;
  color: #333333;
}

.input-wrapper {
  position: relative;
}

/* 输入框样式 */
.input-wrapper input {
  width: 100%;
  padding: 14px 16px 14px 44px;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  font-size: 16px; /* 避免iOS自动放大 */
  transition: all 0.3s ease;
  min-height: 52px; /* 增加高度，优化触摸体验 */
}

.input-wrapper input:focus {
  border-color: #165DFF;
  box-shadow: 0 0 0 2px rgba(22, 93, 255, 0.2);
  outline: none;
}

.input-wrapper i {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #9ca3af;
  font-size: 18px;
}

/* 密码切换按钮 */
.toggle-pwd {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  background: transparent;
  border: none;
  color: #9ca3af;
  cursor: pointer;
  transition: color 0.3s ease;
  padding: 8px; /* 增加点击区域 */
  border-radius: 50%; /* 圆形点击区域 */
}

.toggle-pwd:hover {
  color: #165DFF;
  background-color: rgba(22, 93, 255, 0.05);
}

/* 角色选择器样式 */
.role-selector {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.role-option {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 14px 12px;
  border: 2px solid #e5e7eb;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
  min-height: 56px; /* 固定高度 */
}

.role-option:hover {
  border-color: rgba(22, 93, 255, 0.5);
}

.role-option.active {
  border-color: #165DFF;
  background-color: rgba(22, 93, 255, 0.05);
}

.role-option i:first-child {
  font-size: 18px;
  color: #165DFF;
  margin-right: 8px;
  position: static;
  transform: none;
}

.role-option span {
  font-size: 14px;
  color: #333333;
}

.check-icon {
  position: absolute;
  top: -6px;
  right: -6px;
  width: 20px;
  height: 20px;
  background-color: #165DFF;
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
}

.hidden {
  display: none;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border-width: 0;
}

/* 登录按钮样式 */
.login-btn {
  width: 100%;
  padding: 14px 12px;
  background-color: #165DFF;
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 56px; /* 增加高度，优化触摸体验 */
}

.login-btn:hover {
  background-color: #0e4bdb;
  box-shadow: 0 10px 25px -5px rgba(22, 93, 255, 0.2);
  transform: translateY(-2px);
}

.login-btn:disabled {
  background-color: #a3c2ff;
  cursor: not-allowed;
  box-shadow: none;
  transform: none;
}

/* 表单链接样式 */
.form-links {
  display: flex;
  justify-content: center;
  font-size: 14px;
  margin-top: 20px;
}

.toggle-link {
  color: #165DFF;
  font-weight: 500;
  text-decoration: none;
  transition: color 0.3s ease;
  padding: 8px 16px; /* 增加点击区域 */
  border-radius: 8px;
}

.toggle-link:hover {
  color: #0e4bdb;
  background-color: rgba(22, 93, 255, 0.05);
}

/* 消息提示样式 */
.login-message {
  margin-top: 20px;
  text-align: center;
  font-size: 14px;
  color: #F53F3F;
  padding: 8px 12px;
  border-radius: 8px;
  background-color: rgba(245, 63, 63, 0.05);
}

/* 页脚样式 */
.login-footer {
  text-align: center;
  margin-top: 24px;
  font-size: 12px;
  color: #9ca3af;
}

/* 响应式适配 - 小屏幕设备 */
@media (max-width: 480px) {
  .login-card {
    padding: 30px 20px;
    border-radius: 16px;
  }
  
  .avatar {
    width: 56px;
    height: 56px;
  }
  
  .login-header h2 {
    font-size: 20px;
  }
  
  .input-wrapper input {
    padding: 12px 14px 12px 40px;
    min-height: 48px;
  }
  
  .login-btn {
    min-height: 52px;
    font-size: 15px;
  }
  
  .role-option {
    min-height: 52px;
    padding: 12px 10px;
  }
  
  .form-links {
    margin-top: 16px;
  }
  
  .login-message {
    margin-top: 16px;
    font-size: 13px;
  }
}

/* 响应式适配 - 大屏幕设备 */
@media (min-width: 1024px) {
  .login-card {
    padding: 50px 40px;
  }
  
  .login-container {
    max-width: 500px;
  }
}
</style>

<!-- 引入 Font Awesome 图标 -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/font-awesome@4.7.0/css/font-awesome.min.css">

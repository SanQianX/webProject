import axios from "axios";

// 配置axios默认基础路径（通过Nginx代理，无需指定端口）
axios.defaults.baseURL = "/api";

// 全局配置：请求拦截器，处理通用错误
axios.interceptors.response.use(
  response => response,
  error => {
    // 统一处理错误提示
    const errorMsg = error.response?.data?.detail || error.response?.data?.msg || "操作失败";
    alert(errorMsg);
    return Promise.reject(error);
  }
);

// 注册接口 - 适配后端Form参数
export function registerUser(data) {
  return axios.post(
    '/register',  // 实际请求：http://localhost/api/register → 代理到后端/register
    new URLSearchParams({
      username: data.username,
      password: data.password
    }),
    {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
}

// 用户登录接口
export function loginUser(data) {
  return axios.post(
    '/login/user',  // 实际请求：http://localhost/api/login/user → 代理到后端/login/user
    new URLSearchParams({
      username: data.username,
      password: data.password
    }),
    {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
}

// 管理员登录接口
export function loginAdmin(data) {
  return axios.post(
    '/login/admin',  // 实际请求：http://localhost/api/login/admin → 代理到后端/login/admin
    new URLSearchParams({
      username: data.username,
      password: data.password
    }),
    {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  );
}

// 获取聊天历史记录（已适配代理）
export const getChatHistory = ({ userId }) =>
  axios.get('/chat/messages/history', {  // 实际请求：http://localhost/api/chat/messages/history
    params: { user_id: userId },
  });

// 发送聊天消息（已适配代理）
export const sendChatMessage = ({ userId, content }) =>
  axios.post(
    '/chat/messages/send',  // 实际请求：http://localhost/api/chat/messages/send
    new URLSearchParams({ 
      user_id: userId, 
      content 
    }),
    { headers: { 'Content-Type': 'application/x-www-form-urlencoded' } }
  );

// 管理员回复消息（已适配代理）
export const adminReplyMessage = ({ adminId, userId, content }) =>
  axios.post(
    '/chat/admin/reply',  // 实际请求：http://localhost/api/chat/admin/reply
    new URLSearchParams({
      admin_id: adminId,
      user_id: userId,
      content
    }),
    { headers: { 'Content-Type': 'application/x-www-form-urlencoded' } }
  );

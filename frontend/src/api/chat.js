import axios from "axios";

// 关键修改：使用/api前缀，通过Nginx代理转发，不再直接请求8000端口
const BASE_URL = "/api/chat";  // 已添加/api前缀

// ======================= 用户 =======================

// 用户发送消息
export function sendMessage(user_id, content) {
  return axios.post(
    `${BASE_URL}/messages/send`,
    new URLSearchParams({ user_id, content }),
    { headers: { "Content-Type": "application/x-www-form-urlencoded" } }
  );
}

// 用户获取与管理员的历史聊天记录
export function getChatHistory(user_id) {
  return axios.get(`${BASE_URL}/messages/history`, { params: { user_id } });
}

// ======================= 管理员 =======================

// 管理员收件箱（获取有新消息的用户列表）
export function getAdminInbox(onlyNew = false) {
  return axios.get(`${BASE_URL}/admin/inbox`, { params: { only_new: onlyNew } });
}

// 管理员获取某个用户的会话历史
export function getConversation(userId) {
  return axios.get(`${BASE_URL}/messages/history`, { params: { user_id: userId } });
}

// 管理员回复用户消息
export function replyMessage(admin_id, userId, replyText) {
  return axios.post(
    `${BASE_URL}/admin/reply`,
    new URLSearchParams({ admin_id, user_id: userId, content: replyText }),
    { headers: { "Content-Type": "application/x-www-form-urlencoded" } }
  );
}

/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}", // 确保包含Vue文件路径
  ],
  theme: {
    extend: {
      colors: {
        primary: '#3B82F6',    // 聊天记录恢复-蓝色
        secondary: '#8B5CF6',  // 图片恢复-紫色
        success: '#10B981',    // 视频恢复-绿色
        warning: '#F59E0B',    // 文档恢复-橙色
        danger: '#EF4444',     // 数据加密-红色
      },
    },
  },
  plugins: [],
}
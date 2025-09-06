import { defineConfig } from 'vite';
import vue from '@vitejs/plugin-vue';
// 导入 Node.js 内置的 path 模块（处理文件路径，无需额外安装）
import path from 'path';

export default defineConfig({
  plugins: [vue()], // 保留原有的 Vue 插件配置
  // 关键：添加 @ 路径别名，让 Vite 识别 @ 指向 src 目录
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'), // __dirname 是当前配置文件所在目录（frontend/），映射为 frontend/src
    },
  },
  // 保留原有的开发服务器配置（本地开发用 5173 端口，不影响容器部署）
  server: {
    port: 5173,
    open: true, // 可选：本地启动时自动打开浏览器（开发便捷性优化）
    cors: true, // 可选：本地开发允许跨域（仅影响本地调试，容器部署靠 Nginx 代理）
  },
  // 可选：规范构建输出目录（与前端 Dockerfile 复制路径保持一致）
  build: {
    outDir: 'dist', // 构建输出目录（默认就是 dist，显式定义更清晰）
    assetsDir: 'assets', // 静态资源（CSS/JS/图片）输出子目录
    sourcemap: false, // 生产环境关闭 sourcemap（减小包体积，优化性能）
  },
});
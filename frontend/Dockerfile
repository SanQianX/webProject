FROM node:18-alpine AS build-stage

# 设置工作目录
WORKDIR /app

# 复制依赖文件
COPY package.json package-lock.json ./

# 使用国内npm镜像
RUN npm config set registry https://registry.npmmirror.com/

# 安装依赖
RUN npm ci

# 保留权限修复命令
RUN chmod -R 777 ./*  

# 复制源代码
COPY . .

# 构建应用
RUN npm run build

# 生产阶段
FROM nginx:alpine AS production-stage

# 复制构建产物到Nginx
COPY --from=build-stage /app/dist /usr/share/nginx/html

# 复制自定义Nginx配置（如果有）
COPY nginx/default.conf /etc/nginx/conf.d/default.conf
# 暴露端口
EXPOSE 80

# 启动Nginx
CMD ["nginx", "-g", "daemon off;"]
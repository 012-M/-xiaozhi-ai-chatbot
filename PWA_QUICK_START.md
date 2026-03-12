# 🚀 小智 PWA 安装 - 快速开始

## 📱 3 分钟完成 PWA 安装

---

## 步骤 1️⃣：推送到 GitHub（2 分钟）

### 1. 检查当前状态
```bash
git status
```

### 2. 添加所有文件
```bash
git add .
```

### 3. 提交更改
```bash
git commit -m "feat: 添加 PWA 图标和完整配置"
```

### 4. 推送到 GitHub
```bash
git push origin main
```

> 💡 如果还没有 GitHub 仓库，先创建一个，然后：
> ```bash
> git remote add origin https://github.com/你的用户名/仓库名.git
> git push -u origin main
> ```

---

## 步骤 2️⃣：部署到 Render（2 分钟）

### 1. 访问 Render
打开浏览器，访问：https://render.com

### 2. 注册/登录
- 使用 GitHub 账号登录（推荐）
- 或使用邮箱注册

### 3. 创建新服务
1. 点击右上角 **"New +"** 按钮
2. 选择 **"Web Service"**

### 4. 连接 GitHub 仓库
1. 在 "Connect a repository" 部分，选择你的 GitHub 仓库
2. 如果看不到，点击 "Configure account" 授权 Render 访问你的 GitHub
3. 选择小智的仓库

### 5. 配置部署
Render 会自动检测 `render.yaml` 配置文件，你只需要确认：
- **Name**: xiaozhi-ai-chatbot
- **Region**: Singapore
- **Branch**: main
- **Runtime**: Docker
- **Root Directory**: ./
- **Dockerfile Path**: ./Dockerfile

### 6. 开始部署
点击底部的 **"Create Web Service"** 按钮

### 7. 等待部署完成
- 部署过程通常需要 2-5 分钟
- 你可以看到实时日志
- 状态变为 "Live" 表示部署成功

### 8. 获取访问地址
部署成功后，在页面顶部会看到访问地址，例如：
```
https://xiaozhi-ai-chatbot.onrender.com
```

复制这个地址！

---

## 步骤 3️⃣：安装 PWA（1 分钟）

### 📱 Android 手机

1. 用 **Chrome** 浏览器打开你的云端地址
2. 点击右上角菜单（⋮）
3. 选择 **"安装应用"** 或 **"添加到主屏幕"**
4. 点击 **"安装"**
5. 桌面会出现小智图标 ✅

### 🍎 iPhone / iPad

1. 用 **Safari** 浏览器打开你的云端地址
2. 点击底部分享按钮（↑）
3. 向下滑动，找到 **"添加到主屏幕"**
4. 点击 **"添加"**
5. 主屏幕会出现小智图标 ✅

### 💻 Windows 电脑

1. 用 **Chrome** 或 **Edge** 浏览器打开你的云端地址
2. 地址栏右侧会出现安装图标（⊕ 或 🖥️）
3. 点击图标
4. 点击 **"安装"**
5. 桌面和开始菜单会出现小智图标 ✅

### 🍎 Mac 电脑

1. 用 **Chrome** 或 **Safari** 浏览器打开你的云端地址
2. 地址栏右侧会出现安装图标（⊕ 或 🖥️）
3. 点击图标
4. 点击 **"安装"**
5. 桌面会出现小智图标 ✅

---

## 🎉 完成！

现在你可以：
- ✅ 像原生应用一样打开小智
- ✅ 固定到任务栏或 Dock
- ✅ 分享给朋友，让他们也安装

---

## ❓ 遇到问题？

### Q: 找不到安装选项？
**A**: 确保使用推荐的浏览器：
- Android: Chrome
- iOS: Safari
- 电脑: Chrome 或 Edge

### Q: 部署失败？
**A**: 查看 Render 的部署日志，检查错误信息

### Q: PWA 安装后打不开？
**A**: 确保网络正常，聊天功能需要联网

### Q: 图标显示不出来？
**A**: 清除浏览器缓存，重新安装

---

## 📞 需要帮助？

查看详细文档：
- `DEPLOYMENT.md` - 完整部署指南
- `PWA_INSTALL.md` - PWA 安装详细说明
- `INSTALL_GUIDE.md` - 多平台安装指南

---

**开始安装吧！3 分钟就能在手机上看到小智图标！** 🚀📱✨

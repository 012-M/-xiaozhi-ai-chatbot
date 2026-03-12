# 🚀 部署到 GitHub 和 Render

## 📋 你需要提供的信息

为了帮你完成部署，我需要知道：

1. **GitHub 用户名**：例如 `yourusername`
2. **仓库名称**：例如 `xiaozhi-ai-chatbot`

---

## 方式 A：如果你还没有创建 GitHub 仓库

### 第 1 步：在 GitHub 上创建仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - Repository name: `xiaozhi-ai-chatbot`（或你喜欢的名字）
   - Description: `小智 AI 聊天助手 - 友善幽默的聊天机器人`
   - 选择 Public 或 Private（建议 Public）
   - **不要**勾选 "Add a README file"
   - **不要**勾选 "Add .gitignore"
   - **不要**选择 "Choose a license"
3. 点击 **"Create repository"** 按钮

### 第 2 步：告诉我你的信息

回复我以下信息：
```
GitHub 用户名: [你的用户名]
仓库名称: [xiaozhi-ai-chatbot]
```

我会帮你配置并推送代码！

---

## 方式 B：如果你已经创建了 GitHub 仓库

### 第 1 步：提供仓库地址

回复我你的 GitHub 仓库地址，格式如：
```
https://github.com/你的用户名/仓库名.git
```

或者告诉我：
```
GitHub 用户名: [你的用户名]
仓库名称: [你的仓库名]
```

### 第 2 步：我会帮你推送

我会运行以下命令：
```bash
git remote add origin https://github.com/你的用户名/你的仓库名.git
git branch -M main
git push -u origin main
```

---

## 🔑 如果需要认证

### 使用 GitHub Personal Access Token（推荐）

1. 访问 https://github.com/settings/tokens
2. 点击 **"Generate new token"** → **"Generate new token (classic)"**
3. 设置：
   - Note: `Render Deployment`
   - Expiration: 选择有效期（推荐 30 days 或 No expiration）
   - 勾选 `repo` 权限
4. 点击 **"Generate token"**
5. **复制 token**（只显示一次，请立即复制）
6. 回复我你配置好了，我会帮你推送

推送时密码输入你的 token。

---

## 📱 下一步：Render 部署

推送成功后，我会给你详细的 Render 部署步骤，包括：
1. 注册 Render 账号
2. 连接 GitHub 仓库
3. 配置部署参数
4. 开始部署
5. 安装 PWA 到手机/电脑

---

**现在告诉我你的 GitHub 用户名和仓库名吧！** 😊

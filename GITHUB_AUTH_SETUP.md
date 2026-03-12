# 🔑 GitHub 认证设置

## 需要设置 GitHub 认证才能推送代码

请选择以下一种方式设置认证：

---

## 方式 1：使用 Personal Access Token（推荐，最简单）

### 第 1 步：创建 GitHub Token

1. **访问** https://github.com/settings/tokens
2. **点击** **"Generate new token"** → **"Generate new token (classic)"**
3. **填写**：
   - Note: `Render Deployment`
   - Expiration: `90 days` 或 `No expiration`
   - **勾选** `repo` 权限（这是必须的）
4. **点击** **"Generate token"** 按钮
5. **立即复制** token（格式如：`ghp_xxxxxxxxxxxxxxxx`）

⚠️ **重要**：Token 只显示一次，请立即复制！

### 第 2 步：使用 Token 推送

在终端运行以下命令：

```bash
git push -u origin main
```

当提示输入用户名和密码时：
- **Username**: 输入你的 GitHub 用户名（`012-M`）
- **Password**: 粘贴刚才复制的 Token（不是你的 GitHub 密码！）

---

## 方式 2：使用 SSH 密钥（更安全，但设置稍复杂）

### 第 1 步：生成 SSH 密钥

在终端运行：

```bash
ssh-keygen -t ed25519 -C "012-M@github.com"
```

按回车使用默认位置，不需要设置密码。

### 第 2 步：复制公钥

运行：

```bash
cat ~/.ssh/id_ed25519.pub
```

复制输出的内容（以 `ssh-ed25519` 开头）。

### 第 3 步：添加到 GitHub

1. 访问 https://github.com/settings/ssh/new
2. 粘贴刚才复制的公钥
3. Title: 填写 `Render Deployment`
4. 点击 **"Add SSH key"**

### 第 4 步：修改远程仓库地址为 SSH

运行：

```bash
git remote set-url origin git@github.com:012-M/-xiaozhi-ai-chatbot.git
git push -u origin main
```

---

## 💡 推荐

如果你不熟悉 SSH，**推荐使用方式 1（Personal Access Token）**，只需要 2 分钟。

如果你经常使用 Git，**推荐使用方式 2（SSH 密钥）**，一次设置，永久使用。

---

**选择一种方式，完成后告诉我，我会帮你继续推送！** 😊

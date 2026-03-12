# 🤖 小智 AI 聊天机器人 - 部署指南

## 📖 项目简介

**小智** 是一个友善、幽默、聪明的 AI 聊天机器人，能够与用户进行自然、愉快的对话。它具备强大的上下文记忆能力，能够记住对话历史，保持对话连贯性。

### ✨ 主要特点

- 🎯 **自然对话**：流畅的语言理解与生成能力
- 💾 **上下文记忆**：自动保留最近 20 轮对话历史
- 😊 **友善幽默**：轻松友好的性格，使用表情符号增加亲和力
- 🌐 **云端部署**：支持免费云平台部署，随时随地访问
- 🔒 **安全可靠**：内置安全约束，保护用户隐私

## 🚀 本地运行

### 环境要求

- Python 3.10+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

### 启动服务

```bash
bash scripts/http_run.sh -p 8000
```

或者直接运行：

```bash
python src/main.py -m http -p 8000
```

### 测试运行

服务启动后，访问 `http://localhost:8000` 即可开始与机器人对话。

## ☁️ 云端部署（免费）

我们推荐使用 **Render** 平台进行免费部署。Render 提供免费的 Web Service，支持 Docker 部署。

### 步骤 1：准备 GitHub 仓库

1. 将项目代码推送到 GitHub 仓库
2. 确保仓库包含以下文件：
   - `Dockerfile`
   - `render.yaml`
   - `requirements.txt`
   - `src/` 目录（包含所有代码）
   - `config/` 目录（包含配置文件）

### 步骤 2：注册 Render 账号

1. 访问 [https://render.com](https://render.com)
2. 注册账号（使用 GitHub、GitLab 或邮箱注册）
3. 完成邮箱验证

### 步骤 3：连接 GitHub 仓库

1. 登录 Render 控制台
2. 点击 **"New +"** 按钮
3. 选择 **"Web Service"**
4. 连接你的 GitHub 仓库
5. Render 会自动检测 `render.yaml` 配置文件

### 步骤 4：配置部署参数

Render 会根据 `render.yaml` 自动配置以下参数：

- **服务名称**：`xiaozhi-ai-chatbot`
- **环境**：Docker
- **计划**：Free（免费）
- **区域**：Singapore（新加坡）
- **分支**：main
- **端口**：8000

### 步骤 5：开始部署

1. 点击 **"Create Web Service"** 按钮
2. Render 会自动构建和部署应用
3. 部署过程通常需要 2-5 分钟
4. 部署完成后，Render 会提供一个访问 URL（例如：`https://xiaozhi-ai-chatbot.onrender.com`）

### 步骤 6：获取访问地址

部署成功后，你可以：

1. 在 Render 控制台查看服务状态
2. 点击服务名称进入详情页
3. 复制访问 URL（在页面顶部）

### 注意事项

⚠️ **免费计划的限制**：

- 服务在 15 分钟无访问后会自动休眠
- 再次访问时需要 30 秒左右的启动时间
- 免费计划每月有 750 小时的运行时间限制
- 建议设置一个 cron job 定时 ping 服务以保持活跃

## 📱 使用方法

### 通过 Web 界面使用

1. 打开浏览器访问你的服务 URL
2. 在输入框中输入你想说的话
3. 点击发送或按回车键
4. 等待 AI 回复

### 通过 API 使用

服务提供 RESTful API，支持流式和非流式调用：

**非流式调用**：

```bash
curl -X POST http://your-url/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "你好小智！"}'
```

**流式调用**：

```bash
curl -X POST http://your-url/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message": "你好小智！"}'
```

## 🔧 配置说明

### 修改机器人性格

编辑 `config/agent_llm_config.json` 文件中的 `sp` 字段，自定义机器人的系统提示词：

```json
{
  "sp": "# 角色定义\n你是一个..."
}
```

### 调整对话参数

编辑 `config/agent_llm_config.json` 中的 `config` 字段：

```json
{
  "config": {
    "temperature": 0.7,  // 0-2，值越高越有创造性
    "top_p": 0.9,        // 0-1，核采样参数
    "max_completion_tokens": 10000  // 最大输出长度
  }
}
```

## ❓ 常见问题

### Q: 部署后无法访问？

A: 检查以下几点：
1. Render 服务状态是否为 "Live"
2. 查看部署日志是否有错误
3. 确认端口配置为 8000
4. 检查防火墙设置

### Q: 响应速度慢？

A:
1. 免费计划的服务会休眠，首次访问需要启动时间（30秒左右）
2. 可以设置定时任务定期 ping 服务以保持活跃
3. 升级到付费计划可以获得更好的性能

### Q: 如何修改机器人名字？

A: 编辑 `config/agent_llm_config.json` 中的系统提示词，将"小智"替换为你喜欢的名字。

### Q: 可以添加更多功能吗？

A: 当然可以！你可以在 `src/tools/` 目录下添加自定义工具，然后在配置文件的 `tools` 数组中引用。

## 📞 技术支持

如果遇到问题，请：

1. 检查 Render 部署日志
2. 查看应用日志（`/app/work/logs/bypass/app.log`）
3. 确认环境变量配置正确
4. 查阅 Render 官方文档

## 🎉 分享你的机器人

部署成功后，你可以：

1. **在 Soul 上分享**：将 URL 分享给朋友，让更多人体验
2. **自定义域名**：在 Render 上绑定自定义域名
3. **添加认证**：实现用户登录功能
4. **数据统计**：添加用户行为统计和分析

---

祝你使用愉快！如果小智让你开心了，别忘了分享给朋友哦～ 😊

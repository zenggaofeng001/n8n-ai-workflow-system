# n8n LangChain 节点验证指南

## ✅ 当前状态

根据检查结果：

- ✅ **n8n 正在运行**: http://localhost:5679
- ✅ **使用最新镜像**: n8nio/n8n:latest  
- ✅ **社区节点已启用**: N8N_COMMUNITY_PACKAGES_ENABLED=true
- ✅ **版本**: 1.122.4 (支持 AI 节点)

## 🎯 手动验证步骤（最可靠）

### 步骤 1: 访问 n8n 界面

1. 打开浏览器
2. 访问: **http://localhost:5679**
3. 如果需要登录，使用你的凭证

### 步骤 2: 创建测试工作流

1. 点击左上角的 **"+"** 或 **"New Workflow"**
2. 你会看到一个空白的工作流画布

### 步骤 3: 搜索 AI 节点

1. 点击画布上的 **"+"** 按钮（添加节点）
2. 在搜索框中输入以下关键词，逐个测试：

   **测试关键词列表：**
   - `AI` - 应该显示所有 AI 相关节点
   - `OpenAI` - OpenAI 集成节点
   - `Chat` - 聊天模型节点
   - `Agent` - AI Agent 节点
   - `LangChain` - LangChain 相关节点
   - `Vector` - 向量存储节点
   - `Anthropic` - Claude AI 节点

### 步骤 4: 检查结果

#### ✅ 如果看到这些节点，说明 LangChain 已可用：

**基础 AI 节点：**
- ✅ AI Agent
- ✅ AI Transform
- ✅ Basic LLM Chain
- ✅ Conversational Agent
- ✅ OpenAI Chat Model
- ✅ Anthropic Chat Model

**高级节点：**
- ✅ Vector Store
- ✅ Document Loader
- ✅ Text Splitter
- ✅ Embeddings
- ✅ Memory
- ✅ Tool

#### ❌ 如果看不到任何 AI 节点：

继续下面的故障排除步骤。

## 🔧 故障排除

### 方案 1: 重启容器（最简单）

```bash
docker restart n8n-setup-n8n-1
```

等待 10-15 秒，然后刷新浏览器页面。

### 方案 2: 检查 n8n 设置

1. 在 n8n 界面中，点击右上角的 **设置图标** (⚙️)
2. 查看 **"Community Nodes"** 部分
3. 确保显示为 **"Enabled"** (已启用)

### 方案 3: 查看容器日志

```bash
docker logs n8n-setup-n8n-1 | findstr -i "langchain ai error"
```

查找任何错误信息。

### 方案 4: 检查 Docker Compose 配置

查看你的 docker-compose.yml 文件，确保包含：

```yaml
environment:
  - N8N_COMMUNITY_PACKAGES_ENABLED=true
```

### 方案 5: 完全重建容器

如果以上都不行，尝试完全重建：

```bash
# 停止并删除容器
docker stop n8n-setup-n8n-1
docker rm n8n-setup-n8n-1

# 拉取最新镜像
docker pull n8nio/n8n:latest

# 重新启动
docker-compose up -d
```

## 📸 预期结果截图说明

当你搜索 "AI" 时，应该看到类似这样的节点列表：

```
🔍 搜索: AI

结果:
├─ 🤖 AI Agent
├─ 🔄 AI Transform  
├─ 💬 OpenAI Chat Model
├─ 🧠 Basic LLM Chain
├─ 👤 Conversational Agent
├─ 📊 Vector Store
└─ ... 更多节点
```

## 🎯 创建第一个 AI 工作流

如果节点可用，尝试创建这个简单的测试工作流：

### 工作流结构：

1. **Manual Trigger** (手动触发)
   - 这是起始节点

2. **OpenAI Chat Model** (OpenAI 聊天模型)
   - Model: gpt-3.5-turbo
   - Messages: "Hello, introduce yourself"
   - 需要配置 OpenAI API Key

3. **执行工作流**
   - 点击 "Execute Workflow" 按钮

### 配置 API 密钥：

1. 在 OpenAI 节点中，点击 "Credential to connect with"
2. 选择 "Create New"
3. 输入你的 OpenAI API Key
4. 保存

## 📋 验证清单

完成以下检查：

- [ ] 能访问 http://localhost:5679
- [ ] 能创建新工作流
- [ ] 搜索 "AI" 能看到节点列表
- [ ] 能添加 AI 节点到工作流
- [ ] 能看到 OpenAI、Anthropic 等选项

## 🆘 仍然有问题？

### 收集诊断信息：

```bash
# 1. 检查容器状态
docker ps | findstr n8n

# 2. 查看完整日志
docker logs n8n-setup-n8n-1 > n8n_logs.txt

# 3. 检查环境变量
docker inspect n8n-setup-n8n-1 --format='{{range .Config.Env}}{{println .}}{{end}}' > n8n_env.txt

# 4. 检查 n8n 版本
docker exec n8n-setup-n8n-1 n8n --version
```

### 联系支持：

将以上信息和以下内容一起提供：
- n8n 版本
- Docker 版本
- 操作系统
- 错误截图

## 💡 重要提示

1. **n8n 1.122.4 已内置 AI 节点**，不需要额外安装 npm 包
2. **社区节点已启用**，配置正确
3. **如果看不到节点**，99% 是缓存或重启问题
4. **重启容器通常能解决大部分问题**

## 🎉 成功标志

当你能够：
- ✅ 在节点列表中看到 "AI Agent"
- ✅ 在节点列表中看到 "OpenAI Chat Model"  
- ✅ 能够添加这些节点到工作流
- ✅ 能够配置 API 凭证

**恭喜！LangChain 节点已成功启用！**

---

**下一步**: 查看 `最简单的解决方案.md` 了解如何使用这些节点。

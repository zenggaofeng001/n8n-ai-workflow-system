# n8n LangChain 节点完整安装指南

## 📋 重要说明

你的 n8n 版本是 **1.122.4**，这个版本已经**内置了 LangChain 节点**，不需要额外安装 npm 包。

## ✅ 快速启用（推荐）

### 步骤 1: 运行启用脚本

```bash
enable_langchain_nodes.bat
```

### 步骤 2: 重启容器

```bash
docker restart n8n-setup-n8n-1
```

### 步骤 3: 验证节点

1. 访问 http://localhost:5679
2. 创建新工作流
3. 搜索 "AI" 或 "Chat"

## 🔧 手动配置方法

如果自动脚本不工作，可以手动配置：

### 方法 1: 通过 Docker Compose 配置环境变量

编辑你的 `docker-compose.yml` 文件，添加以下环境变量：

```yaml
environment:
  - N8N_COMMUNITY_PACKAGES_ENABLED=true
  - N8N_AI_ENABLED=true
  - NODE_FUNCTION_ALLOW_BUILTIN=*
  - NODE_FUNCTION_ALLOW_EXTERNAL=*
```

然后重启：

```bash
docker-compose down
docker-compose up -d
```

### 方法 2: 在 n8n 界面中启用

1. 访问 http://localhost:5679
2. 进入 **Settings** (设置)
3. 找到 **Community Nodes** (社区节点)
4. 确保已启用

## 📦 可用的 LangChain 节点

n8n 1.122.4 内置以下 AI/LangChain 节点：

### 基础 AI 节点
- **OpenAI Chat Model** - 使用 GPT-3.5/GPT-4
- **Anthropic Chat Model** - 使用 Claude
- **Google PaLM Chat Model** - 使用 Google AI
- **Ollama Chat Model** - 本地 LLM

### Agent 节点
- **AI Agent** - 创建智能代理
- **Agent Executor** - 执行代理任务

### Chain 节点
- **Basic LLM Chain** - 基础 LLM 链
- **Conversation Chain** - 对话链
- **Question and Answer Chain** - 问答链

### 向量存储节点
- **Pinecone Vector Store** - Pinecone 向量数据库
- **Supabase Vector Store** - Supabase 向量存储
- **In-Memory Vector Store** - 内存向量存储

### 文档处理节点
- **Document Loader** - 加载文档
- **Text Splitter** - 文本分割
- **Embeddings** - 文本嵌入

## 🔑 配置 API 密钥

### 在 n8n 界面中配置

1. 访问 http://localhost:5679
2. 进入 **Settings** > **Credentials**
3. 添加新凭证：
   - **OpenAI API** - 输入你的 OpenAI API Key
   - **Anthropic API** - 输入你的 Anthropic API Key
   - **Google PaLM API** - 输入你的 Google API Key

### 通过环境变量配置

创建 `.env` 文件：

```env
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
GOOGLE_API_KEY=your-google-key-here
```

在 docker-compose.yml 中引用：

```yaml
environment:
  - OPENAI_API_KEY=${OPENAI_API_KEY}
  - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
  - GOOGLE_API_KEY=${GOOGLE_API_KEY}
```

## 🧪 测试 LangChain 节点

### 简单测试工作流

1. 创建新工作流
2. 添加 **Manual Trigger** 节点
3. 添加 **OpenAI Chat Model** 节点
4. 配置：
   - Model: gpt-3.5-turbo
   - Messages: "Hello, how are you?"
5. 执行工作流

## ❌ 常见问题

### 问题 1: 看不到 AI 节点

**原因**: 环境变量未正确设置

**解决方案**:
```bash
# 检查环境变量
docker exec n8n-setup-n8n-1 printenv | findstr N8N

# 重启容器
docker restart n8n-setup-n8n-1
```

### 问题 2: API 调用失败

**原因**: API 密钥未配置或无效

**解决方案**:
1. 检查 API 密钥是否正确
2. 在 n8n 界面中重新配置凭证
3. 确保 API 密钥有足够的配额

### 问题 3: 节点执行错误

**原因**: 依赖包缺失

**解决方案**:
```bash
# 进入容器
docker exec -it n8n-setup-n8n-1 sh

# 检查 node_modules
ls -la /usr/local/lib/node_modules/n8n/node_modules/ | grep langchain

# 如果缺失，安装
cd /usr/local/lib/node_modules/n8n
npm install
```

## 📚 参考资源

- [n8n AI 节点文档](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain/)
- [LangChain 文档](https://js.langchain.com/)
- [n8n 社区论坛](https://community.n8n.io/)

## 🎯 下一步

1. ✅ 确认节点可见
2. ✅ 配置 API 密钥
3. ✅ 创建测试工作流
4. ✅ 开始构建 AI 应用

---

**提示**: 如果所有方法都不工作，可能需要升级到最新版本的 n8n：

```bash
docker pull n8nio/n8n:latest
docker-compose up -d
```

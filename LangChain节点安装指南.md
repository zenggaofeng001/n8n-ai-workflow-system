# n8n LangChain 社区节点安装指南

## 📋 概述

本指南将帮助你在 Docker 中的 n8n (端口 5679:5678) 正确安装和配置 LangChain 社区节点。

## 🚀 快速安装

### 方法一：使用安装脚本（推荐）

#### Windows 用户
```bash
install_langchain_nodes.bat
```

#### Linux/Mac 用户
```bash
chmod +x install_langchain_nodes.sh
./install_langchain_nodes.sh
```

### 方法二：使用 Docker Compose 自动安装

1. **停止现有容器**
```bash
docker stop n8n-upgraded
docker rm n8n-upgraded
```

2. **启动新配置的容器**
```bash
docker-compose -f docker-compose-n8n-ai.yml up -d
```

容器启动时会自动安装所有 LangChain 相关包。

### 方法三：手动安装

如果你的容器已经在运行，可以手动安装：

```bash
# 进入容器
docker exec -it n8n-upgraded sh

# 安装 LangChain 包
npm install -g @langchain/community
npm install -g n8n-nodes-langchain
npm install -g langchain
npm install -g @langchain/core
npm install -g @langchain/openai
npm install -g @langchain/anthropic

# 退出容器
exit

# 重启容器
docker restart n8n-upgraded
```

## 🔧 环境变量配置

### 1. 创建 .env 文件

```bash
cp .env.example .env
```

### 2. 编辑 .env 文件，添加你的 API 密钥

```env
# OpenAI (用于 GPT-3.5, GPT-4)
OPENAI_API_KEY=sk-your-openai-key-here

# Anthropic (用于 Claude)
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here

# Google Gemini
GOOGLE_API_KEY=your-google-api-key-here
GEMINI_API_KEY=your-gemini-api-key-here

# LangChain (可选)
LANGCHAIN_API_KEY=your-langchain-key-here
```

### 3. 重启容器以应用环境变量

```bash
docker-compose -f docker-compose-n8n-ai.yml down
docker-compose -f docker-compose-n8n-ai.yml up -d
```

## ✅ 验证安装

### 使用验证脚本

```bash
python verify_langchain_installation.py
```

### 手动验证

1. **访问 n8n**
   - URL: http://localhost:5679
   - 用户名: admin
   - 密码: admin123

2. **创建新工作流**
   - 点击 "New Workflow"

3. **搜索 LangChain 节点**
   - 在节点搜索框中输入 "langchain" 或 "AI"
   - 应该能看到以下节点：
     - LangChain Chat Model
     - LangChain Agent
     - LangChain Vector Store
     - LangChain Document Loader
     - LangChain Text Splitter
     - 等等...

### 检查容器日志

```bash
docker logs -f n8n-upgraded
```

查找类似以下的成功消息：
```
✅ LangChain 节点安装完成
🚀 启动 n8n...
```

## 📦 已安装的包

安装脚本会安装以下 npm 包：

1. **@langchain/community** - LangChain 社区集成
2. **n8n-nodes-langchain** - n8n 的 LangChain 节点
3. **langchain** - LangChain 核心库
4. **@langchain/core** - LangChain 核心功能
5. **@langchain/openai** - OpenAI 集成
6. **@langchain/anthropic** - Anthropic Claude 集成

## 🔍 常见问题

### 问题 1: 容器启动后找不到 LangChain 节点

**解决方案:**
1. 检查环境变量是否正确设置
2. 重启容器: `docker restart n8n-upgraded`
3. 查看日志: `docker logs n8n-upgraded`

### 问题 2: npm 安装失败

**解决方案:**
1. 检查网络连接
2. 尝试使用国内镜像:
```bash
docker exec -it n8n-upgraded npm config set registry https://registry.npmmirror.com
```
3. 重新运行安装脚本

### 问题 3: API 密钥不生效

**解决方案:**
1. 确保 .env 文件在 docker-compose.yml 同一目录
2. 检查 .env 文件格式（不要有多余空格）
3. 重新启动容器: `docker-compose -f docker-compose-n8n-ai.yml restart`

### 问题 4: 权限错误

**解决方案:**
```bash
# 给予脚本执行权限
chmod +x install_langchain_nodes.sh

# 或使用 sudo (Linux/Mac)
sudo ./install_langchain_nodes.sh
```

## 🎯 使用示例

### 示例 1: 使用 OpenAI Chat Model

1. 添加 "LangChain Chat Model" 节点
2. 选择 "OpenAI" 作为模型提供商
3. 配置 API 密钥（从环境变量自动读取）
4. 设置模型名称（如 "gpt-3.5-turbo"）
5. 连接到其他节点使用

### 示例 2: 创建 AI Agent

1. 添加 "LangChain Agent" 节点
2. 配置 Chat Model
3. 添加工具（Tools）
4. 设置 Agent 类型
5. 执行工作流

## 📚 相关资源

- [n8n 官方文档](https://docs.n8n.io/)
- [LangChain 文档](https://js.langchain.com/)
- [n8n LangChain 节点文档](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain/)

## 🆘 获取帮助

如果遇到问题：

1. 查看容器日志: `docker logs -f n8n-upgraded`
2. 运行验证脚本: `python verify_langchain_installation.py`
3. 检查 n8n 社区论坛
4. 提交 GitHub Issue

## 📝 更新日志

- **2024-12-07**: 初始版本，支持完整的 LangChain 节点安装

---

**提示**: 安装完成后，建议重启浏览器以确保所有更改生效。

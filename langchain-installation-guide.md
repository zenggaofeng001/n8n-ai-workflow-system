# LangChain 节点安装指南

## 方法 1: 容器内安装 (推荐)

### 使用 root 权限安装
```bash
# 以 root 身份进入容器并安装
docker exec -u root n8n-setup-n8n-1 npm install -g @n8n/n8n-nodes-langchain

# 重启 n8n 容器使更改生效
docker restart n8n-setup-n8n-1
```

### 验证安装
```bash
# 检查是否安装成功
docker exec n8n-setup-n8n-1 npm list -g --depth=0 | grep langchain
```

---

## 方法 2: n8n Web UI 安装

1. 访问 n8n: http://localhost:5679
2. 登录后进入 **Settings** (设置)
3. 点击 **Community Nodes** (社区节点)
4. 点击 **Install** 按钮
5. 输入包名: `@n8n/n8n-nodes-langchain`
6. 点击 **Install** 并等待安装完成

![安装步骤示意](https://docs.n8n.io/images/community-nodes/install-community-node.gif)

---

## 方法 3: 更新 Docker Compose (重建容器)

编辑 `docker-compose-n8n-ai.yml`:

```yaml
version: '3.8'

services:
  n8n:
    image: n8nio/n8n:latest
    container_name: n8n-upgraded
    restart: unless-stopped
    ports:
      - "5679:5678"
    environment:
      - N8N_COMMUNITY_PACKAGES_ENABLED=true
      - N8N_LANGCHAIN_ENABLED=true        # 新增
      - N8N_AI_ENABLED=true               # 新增
      
      # 基础配置
      - N8N_USER_FOLDER=/home/node/.n8n
      - N8N_BASIC_AUTH_ACTIVE=false
      - WEBHOOK_URL=http://localhost:5679/
    volumes:
      - n8n_data:/home/node/.n8n
    command: >
      sh -c "
      npm install -g @n8n/n8n-nodes-langchain && 
      n8n start
      "

volumes:
  n8n_data:
```

然后重建容器:
```bash
docker-compose -f docker-compose-n8n-ai.yml up -d --force-recreate
```

---

## 安装后验证

### 1. 检查节点是否可用
访问 n8n -> **Credentials** -> 搜索 "OpenAI" 或 "ChatGPT"

应该能看到 LangChain 相关的节点:
- OpenAI Chat Model
- Vector Store
- Text Splitter
- Embeddings
- etc.

### 2. 创建测试工作流

```json
{
  "nodes": [
    {
      "type": "n8n-nodes-base.manualTrigger",
      "name": "Manual Trigger"
    },
    {
      "type": "@n8n/n8n-nodes-langchain.chatOpenAI",
      "name": "ChatGPT"
    }
  ]
}
```

如果能成功添加 LangChain 节点，说明安装成功！

---

## 常见问题

### Q: 安装失败提示权限错误
**A**: 使用 `docker exec -u root` 以 root 权限运行命令

### Q: 安装后看不到节点
**A**: 重启容器: `docker restart n8n-setup-n8n-1`

### Q: 版本兼容性问题
**A**: 确保 n8n 版本 >= 1.0，建议使用最新版

---

## 📚 相关文档

- [n8n Community Nodes 官方文档](https://docs.n8n.io/integrations/community-nodes/)
- [LangChain Nodes GitHub](https://github.com/n8n-io/n8n/tree/master/packages/@n8n/nodes-langchain)
- [n8n AI Agent 教程](https://docs.n8n.io/ai/)

# n8n 集成 GitHub 知识库方案

## 方案概述

使用 GitHub 作为 n8n AI 应用的知识库和配置中心。

## 架构设计

```
┌─────────────────┐
│   n8n 工作流    │
│                 │
│  ┌──────────┐   │      GitHub API        ┌──────────────────┐
│  │HTTP请求  │───┼──────────────────────→│  GitHub 仓库     │
│  └──────────┘   │      (读取知识库)       │                  │
│                 │                         │ • 提示词库       │
│  ┌──────────┐   │                         │ • 工作流模板     │
│  │AI处理    │   │                         │ • 节点知识       │
│  └──────────┘   │                         │ • 配置文件       │
└─────────────────┘                         └──────────────────┘
```

## 实现步骤

### 1. 创建 GitHub Personal Access Token

1. 访问：https://github.com/settings/tokens
2. 点击 "Generate new token (classic)"
3. 名称：`n8n-api-access`
4. 权限：勾选 `repo` (完整仓库访问)
5. 点击生成并**保存 token**

### 2. 在 n8n 中配置凭证

1. 打开 n8n：http://localhost:5679
2. 点击右上角用户头像 → Credentials
3. 创建新凭证：
   - 类型：`Header Auth`
   - Name: `GitHub API Token`
   - Header Name: `Authorization`
   - Header Value: `token ghp_你的token`

### 3. n8n 工作流示例 - 读取知识库

**节点配置：**

#### Node 1: HTTP Request - 获取提示词
```json
{
  "method": "GET",
  "url": "https://api.github.com/repos/zenggaofeng001/n8n-ai-workflow-system/contents/knowledge_base/prompts.json",
  "authentication": "predefinedCredentialType",
  "nodeCredentialType": "headerAuth",
  "options": {
    "headers": {
      "Accept": "application/vnd.github.v3.raw"
    }
  }
}
```

#### Node 2: Code - 解析数据
```javascript
// 解析 GitHub 返回的内容
const content = items[0].json;

// 如果返回的是 base64 编码
if (content.encoding === 'base64') {
  const decoded = Buffer.from(content.content, 'base64').toString('utf-8');
  const data = JSON.parse(decoded);
  return [{ json: data }];
}

// 如果直接返回内容（使用 raw 格式）
return items;
```

### 4. 使用场景示例

#### 场景 1: 动态加载 AI 提示词

```
Trigger → 获取提示词库 → AI处理 → 响应
```

**优势：**
- 提示词集中管理
- 修改无需重启服务
- 支持版本控制

#### 场景 2: 工作流模板市场

```
用户请求 → 搜索模板库 → 下载模板 → 导入n8n
```

#### 场景 3: 知识库查询

```
问题输入 → 搜索文档库 → RAG处理 → AI回答
```

## 数据组织结构

建议的仓库目录结构：

```
n8n-ai-workflow-system/
├── knowledge_base/           # 知识库
│   ├── prompts/             # AI提示词
│   │   ├── writer.json
│   │   ├── critic.json
│   │   └── analyzer.json
│   ├── templates/           # 工作流模板
│   │   ├── email-automation.json
│   │   └── api-integration.json
│   └── docs/               # 文档
│       └── best-practices.md
├── configs/                 # 配置文件
│   ├── credentials.example.json
│   └── settings.json
└── data/                    # 轻量级数据
    └── reference-data.json
```

## API 使用限制

**GitHub API 限制：**
- 未认证：60 请求/小时
- 认证：5000 请求/小时
- 推荐：添加缓存机制

**建议：**
```javascript
// 在 n8n Code 节点中添加缓存
const cache = {};
const CACHE_TTL = 3600000; // 1小时

if (cache.knowledge && Date.now() - cache.timestamp < CACHE_TTL) {
  return [{ json: cache.knowledge }];
}

// 获取新数据
cache.knowledge = fetchFromGitHub();
cache.timestamp = Date.now();
```

## 性能优化建议

1. **使用 raw 格式**：减少解码开销
2. **批量获取**：一次请求获取多个文件
3. **本地缓存**：减少API调用
4. **CDN加速**：使用 jsDelivr CDN
   ```
   https://cdn.jsdelivr.net/gh/zenggaofeng001/n8n-ai-workflow-system@main/knowledge_base/prompts.json
   ```

## 安全注意事项

1. ⚠️ **不要**在仓库中存储：
   - API Keys
   - 密码
   - 敏感用户数据

2. ✅ **可以**存储：
   - 公开知识
   - 工作流模板
   - 配置示例（脱敏后）

## 替代方案对比

| 方案 | 优势 | 劣势 | 适用场景 |
|------|------|------|----------|
| **GitHub** | 版本控制、免费、易用 | API限流、写入慢 | 知识库、模板 |
| **数据库** | 快速读写、无限制 | 需要维护、成本 | 用户数据、日志 |
| **对象存储** | 大文件、CDN | 需要配置 | 图片、视频 |
| **Redis** | 极速缓存 | 数据易失 | 临时数据、缓存 |

## 推荐架构

```
n8n AI 应用
    ├── GitHub (知识库、模板、配置)
    ├── SQLite/PostgreSQL (用户数据、工作流记录)
    └── Redis (可选，缓存热数据)
```

## 快速测试

运行以下命令测试 GitHub API：

```bash
curl -H "Authorization: token 你的token" \
  https://api.github.com/repos/zenggaofeng001/n8n-ai-workflow-system/contents/README.md
```

---

**总结：GitHub 非常适合作为 n8n AI 的知识库！**

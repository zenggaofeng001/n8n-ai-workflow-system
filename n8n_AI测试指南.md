# n8n AI 完整功能测试指南

## 🎯 测试目标

在 n8n 5679 端口上验证所有 AI 功能是否正常工作。

---

## 🚀 快速开始

### 方法 1: 一键测试（推荐）

```bash
# Windows
双击运行: 一键测试n8n_AI.bat

# 或命令行
python test_n8n_ai_e2e.py
```

### 方法 2: 分步测试

按照下面的步骤逐个测试每个功能。

---

## 📋 测试清单

### ✅ 测试 1: n8n 服务连接

**目标**: 验证 n8n 在 5679 端口正常运行

**步骤**:
1. 打开浏览器
2. 访问: http://localhost:5679
3. 应该看到 n8n 界面

**预期结果**:
- ✅ 页面正常加载
- ✅ 可以看到工作流列表
- ✅ 界面响应正常

**命令行测试**:
```bash
curl http://localhost:5679
```

---

### ✅ 测试 2: AI 后端服务

**目标**: 验证 AI 后端服务正常运行

**步骤**:
1. 启动 AI 后端
   ```bash
   python n8n_ai_backend_v2.py
   ```

2. 访问健康检查
   ```bash
   curl http://localhost:8020/health
   ```

**预期结果**:
```json
{
  "status": "ok",
  "gemini": true,
  "nodes": 596,
  "best_practices": 3
}
```

**检查项**:
- ✅ `gemini: true` - Gemini API 已配置
- ✅ `nodes: 596` - 节点已加载
- ✅ `best_practices: 3` - 最佳实践已加载

---

### ✅ 测试 3: 创建简单工作流

**目标**: 测试 AI 创建基础工作流

**步骤**:
1. 发送 API 请求
   ```bash
   curl -X POST http://localhost:8020/api/v2/generate-workflow \
     -H "Content-Type: application/json" \
     -d '{"prompt": "创建一个简单的工作流，包含HTTP请求节点"}'
   ```

2. 或使用 Python 脚本
   ```python
   import requests
   
   response = requests.post(
       'http://localhost:8020/api/v2/generate-workflow',
       json={"prompt": "创建一个简单的工作流，包含HTTP请求节点"}
   )
   
   print(response.json())
   ```

**预期结果**:
```json
{
  "success": true,
  "workflow": {
    "name": "AI 生成: 创建一个简单的工作流...",
    "nodes": [...],
    "connections": {...}
  },
  "steps": [
    {"number": 1, "name": "分类提示", "status": "完成"},
    {"number": 2, "name": "获取最佳实践", "status": "完成"},
    ...
  ]
}
```

**检查项**:
- ✅ `success: true`
- ✅ 工作流包含节点
- ✅ 执行了 12 个步骤
- ✅ 节点已正确连接

---

### ✅ 测试 4: 创建复杂工作流（RAG）

**目标**: 测试 AI 创建复杂的 RAG 工作流

**步骤**:
1. 发送复杂提示词
   ```bash
   curl -X POST http://localhost:8020/api/v2/generate-workflow \
     -H "Content-Type: application/json" \
     -d '{
       "prompt": "创建一个RAG文档问答工作流，包含文档上传、向量化、聊天查询功能"
     }'
   ```

**预期结果**:
- ✅ 生成包含 6-10 个节点的工作流
- ✅ 包含文件上传节点
- ✅ 包含向量存储节点
- ✅ 包含聊天触发器
- ✅ 包含 AI 模型节点
- ✅ 提供验证结果
- ✅ 提供优化建议

**验证点**:
```json
{
  "validation": {
    "valid": true,
    "errors": [],
    "warnings": [...]
  },
  "suggestions": [
    {
      "type": "error_handling",
      "title": "添加错误处理",
      "description": "建议添加 Error Trigger 节点"
    }
  ]
}
```

---

### ✅ 测试 5: 节点搜索

**目标**: 测试节点搜索功能

**步骤**:
1. 搜索 HTTP 节点
   ```bash
   curl "http://localhost:8020/api/search-nodes?query=HTTP"
   ```

2. 搜索 AI 节点
   ```bash
   curl "http://localhost:8020/api/search-nodes?query=OpenAI"
   ```

**预期结果**:
```json
{
  "success": true,
  "nodes": [
    {
      "name": "n8n-nodes-base.httpRequest",
      "displayName": "HTTP Request",
      "description": "Makes an HTTP request..."
    }
  ],
  "count": 5
}
```

**检查项**:
- ✅ 搜索 "HTTP" 返回相关节点
- ✅ 搜索 "OpenAI" 返回 AI 节点
- ✅ 搜索 "Gmail" 返回邮件节点
- ✅ 搜索 "Database" 返回数据库节点

---

### ✅ 测试 6: 节点解释

**目标**: 测试 AI 解释节点功能

**步骤**:
1. 请求解释 HTTP Request 节点
   ```bash
   curl -X POST http://localhost:8020/api/explain-node \
     -H "Content-Type: application/json" \
     -d '{"node_type": "n8n-nodes-base.httpRequest"}'
   ```

**预期结果**:
```json
{
  "success": true,
  "explanation": "HTTP Request 节点用于发送 HTTP 请求...\n\n主要参数:\n1. Method: GET/POST/PUT/DELETE\n2. URL: 请求地址\n3. Authentication: 认证方式\n\n使用场景:\n- API 集成\n- 数据获取\n- Webhook 调用"
}
```

**检查项**:
- ✅ 返回详细解释
- ✅ 包含参数说明
- ✅ 包含使用场景
- ✅ 包含最佳实践

---

### ✅ 测试 7: 工作流优化

**目标**: 测试工作流优化建议

**步骤**:
1. 提交工作流进行分析
   ```bash
   curl -X POST http://localhost:8020/api/optimize-workflow \
     -H "Content-Type: application/json" \
     -d @workflow.json
   ```

**预期结果**:
```json
{
  "success": true,
  "suggestions": [
    {
      "type": "error_handling",
      "title": "添加错误处理",
      "description": "建议添加 Error Trigger 节点捕获异常"
    },
    {
      "type": "logging",
      "title": "添加日志记录",
      "description": "建议添加 Set 节点记录关键步骤"
    }
  ]
}
```

**检查项**:
- ✅ 提供错误处理建议
- ✅ 提供日志记录建议
- ✅ 提供性能优化建议
- ✅ 提供最佳实践建议

---

### ✅ 测试 8: 浏览器集成

**目标**: 测试浏览器脚本集成

**步骤**:

#### 8.1 安装 Tampermonkey

1. 打开浏览器扩展商店
   - Chrome: https://chrome.google.com/webstore
   - Edge: https://microsoftedge.microsoft.com/addons

2. 搜索 "Tampermonkey"

3. 点击 "添加到浏览器"

#### 8.2 安装 AI 助手脚本

1. 点击 Tampermonkey 图标

2. 选择 "管理面板"

3. 点击 "+" 创建新脚本

4. 打开 `n8n-ai-integration.user.js`

5. 复制全部内容并粘贴

6. 按 Ctrl+S 保存

#### 8.3 测试界面

1. 访问: http://localhost:5679

2. 在右下角应该看到紫色的 AI 助手面板 🤖

3. 点击面板，输入测试消息

**预期结果**:
- ✅ AI 助手面板显示
- ✅ 可以输入消息
- ✅ AI 响应正常
- ✅ 快捷按钮可用

**测试对话**:
```
用户: 你好
AI: 你好！我是 n8n AI 助手...

用户: 创建一个发送邮件的工作流
AI: ✅ 工作流创建成功！...
```

---

## 📊 测试报告

### 自动生成报告

运行测试后，会自动生成报告：

```
n8n_ai_e2e_test_report.json
```

**报告内容**:
```json
{
  "timestamp": "2024-12-07 16:00:00",
  "summary": {
    "total": 8,
    "passed": 7,
    "failed": 0,
    "warned": 1,
    "success_rate": 87.5
  },
  "results": [...]
}
```

### 查看报告

```bash
# 查看 JSON 报告
cat n8n_ai_e2e_test_report.json

# 或在浏览器中打开
start n8n_ai_e2e_test_report.json
```

---

## 🐛 故障排查

### 问题 1: n8n 连接失败

**错误**: `Connection refused`

**解决**:
1. 检查 n8n 是否运行
   ```bash
   docker ps | findstr n8n
   ```

2. 确认端口正确
   ```bash
   netstat -ano | findstr 5679
   ```

3. 重启 n8n
   ```bash
   docker restart n8n-setup-n8n-1
   ```

---

### 问题 2: AI 后端连接失败

**错误**: `Connection refused`

**解决**:
1. 启动 AI 后端
   ```bash
   python n8n_ai_backend_v2.py
   ```

2. 检查端口
   ```bash
   netstat -ano | findstr 8020
   ```

3. 查看日志
   ```bash
   # 查看控制台输出
   ```

---

### 问题 3: Gemini API 错误

**错误**: `Gemini 未配置` 或 `API Key 无效`

**解决**:
1. 设置 API Key
   ```bash
   set GEMINI_API_KEY=your_api_key_here
   ```

2. 验证 API Key
   - 访问: https://aistudio.google.com/app/apikey
   - 确认 Key 有效

3. 重启服务
   ```bash
   python n8n_ai_backend_v2.py
   ```

---

### 问题 4: 工作流创建失败

**错误**: `生成的工作流格式错误`

**解决**:
1. 检查提示词
   - 提供更详细的描述
   - 避免过于复杂的需求

2. 查看执行步骤
   - 检查哪一步失败
   - 查看错误信息

3. 重试
   - 简化提示词
   - 分步骤创建

---

### 问题 5: 浏览器脚本不显示

**错误**: AI 助手面板不显示

**解决**:
1. 确认 Tampermonkey 已安装并启用

2. 检查脚本状态
   - 打开 Tampermonkey 管理面板
   - 确认脚本已启用

3. 刷新页面
   - 按 F5 刷新
   - 或 Ctrl+Shift+R 强制刷新

4. 查看控制台
   - 按 F12 打开开发者工具
   - 查看 Console 标签
   - 应该看到: "✅ n8n AI Assistant 已加载"

---

## 📈 性能基准

### 预期性能指标

| 操作 | 预期时间 | 说明 |
|-----|---------|------|
| 简单工作流生成 | 10-20秒 | 2-3个节点 |
| 复杂工作流生成 | 30-60秒 | 6-10个节点 |
| 节点搜索 | < 1秒 | 本地搜索 |
| 节点解释 | 10-20秒 | AI 生成 |
| 工作流优化 | 15-30秒 | AI 分析 |

### 影响因素

- **网络延迟**: Gemini API 响应时间
- **提示词复杂度**: 越复杂越慢
- **节点数量**: 节点越多越慢
- **系统负载**: CPU/内存使用率

---

## ✅ 测试通过标准

### 基本标准（必须）

- ✅ n8n 服务正常运行
- ✅ AI 后端服务正常运行
- ✅ 可以创建简单工作流
- ✅ 节点搜索功能正常
- ✅ 浏览器脚本可以加载

### 完整标准（推荐）

- ✅ 所有 8 项测试通过
- ✅ 成功率 > 90%
- ✅ 可以创建复杂工作流
- ✅ 工作流验证功能正常
- ✅ 优化建议功能正常

---

## 🎯 下一步

### 测试通过后

1. **开始使用**
   - 访问 http://localhost:5679
   - 使用 AI 助手创建工作流

2. **探索功能**
   - 尝试不同的提示词
   - 创建各种类型的工作流
   - 使用优化建议

3. **反馈改进**
   - 记录使用体验
   - 报告问题
   - 提出建议

### 测试失败后

1. **查看报告**
   - 打开 `n8n_ai_e2e_test_report.json`
   - 查看失败的测试

2. **排查问题**
   - 按照故障排查指南
   - 检查服务状态
   - 查看日志

3. **重新测试**
   - 修复问题后
   - 重新运行测试
   - 确认通过

---

## 📞 获取帮助

### 文档

- **使用指南**: `n8n_AI助手使用指南.md`
- **流程对比**: `官方流程对比总结.md`
- **完整说明**: `README-n8n_AI完整版.md`

### 日志

```bash
# AI 后端日志
python n8n_ai_backend_v2.py

# n8n 日志
docker logs n8n-setup-n8n-1

# 浏览器控制台
F12 -> Console
```

### 社区

- n8n 官方文档: https://docs.n8n.io
- n8n 社区: https://community.n8n.io

---

## 🎉 总结

完成所有测试后，你将验证：

✅ n8n AI 系统完全可用  
✅ 所有功能正常工作  
✅ 可以创建各种工作流  
✅ 浏览器集成正常  
✅ 性能符合预期  

**立即开始测试，体验 AI 驱动的工作流创建！**

---

**文档版本**: 1.0  
**更新时间**: 2024-12-07  
**测试工具**: `test_n8n_ai_e2e.py`

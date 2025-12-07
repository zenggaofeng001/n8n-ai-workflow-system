# n8n AI 自动启动版 - 完整指南

## 🎯 一键启动，立即测试

现在 AI 后端可以自动启动，无需手动操作！

---

## 🚀 快速开始（3 步）

### 步骤 1: 设置 API Key

```bash
# Windows
set GEMINI_API_KEY=your_api_key_here

# Linux/Mac
export GEMINI_API_KEY=your_api_key_here
```

### 步骤 2: 运行测试

```bash
# 双击运行
完整测试n8n_AI.bat

# 或命令行
python test_n8n_ai_e2e.py
```

### 步骤 3: 查看结果

测试会自动：
1. ✅ 检查环境
2. ✅ 启动 AI 后端
3. ✅ 运行所有测试
4. ✅ 生成报告

---

## 📦 已创建的文件

### 自动启动相关

1. **`auto_start_ai_backend.py`** - 自动启动脚本
   - 检查依赖
   - 安装缺失包
   - 启动服务
   - 验证状态

2. **`完整测试n8n_AI.bat`** - 一键测试脚本
   - 自动启动 AI 后端
   - 运行完整测试
   - 生成报告

3. **`docker-compose-with-ai.yml`** - Docker 配置
   - n8n + AI 后端一起启动
   - 自动重启
   - 健康检查

4. **`Dockerfile.ai-backend`** - AI 后端 Docker 镜像

5. **`requirements-ai-backend.txt`** - Python 依赖

6. **`自动启动配置指南.md`** - 详细配置文档

---

## 🎮 使用方法

### 方法 1: 一键测试（最简单）

```bash
# Windows
双击: 完整测试n8n_AI.bat
```

**自动执行:**
- 检查 Python 环境
- 检查依赖包
- 启动 AI 后端（新窗口）
- 等待服务就绪
- 运行完整测试
- 生成测试报告

---

### 方法 2: 测试时自动启动

```bash
# 直接运行测试
python test_n8n_ai_e2e.py

# 如果 AI 后端未运行，会自动启动
```

**智能检测:**
- 检测 AI 后端是否运行
- 如果未运行，自动启动
- 等待服务就绪
- 继续测试

---

### 方法 3: 手动启动

```bash
# 单独启动 AI 后端
python auto_start_ai_backend.py

# 然后运行测试
python test_n8n_ai_e2e.py
```

---

### 方法 4: Docker Compose（生产环境）

```bash
# 1. 创建 .env 文件
echo GEMINI_API_KEY=your_key_here > .env

# 2. 启动所有服务
docker-compose -f docker-compose-with-ai.yml up -d

# 3. 查看日志
docker-compose -f docker-compose-with-ai.yml logs -f

# 4. 停止服务
docker-compose -f docker-compose-with-ai.yml down
```

---

## 📊 测试内容

### 8 项完整测试

1. ✅ **n8n 服务连接** (5679端口)
2. ✅ **AI 后端服务** (8020端口，自动启动)
3. ✅ **创建简单工作流**
4. ✅ **创建复杂工作流** (RAG)
5. ✅ **节点搜索**
6. ✅ **节点解释**
7. ✅ **工作流优化**
8. ✅ **浏览器集成**

---

## 🔍 自动启动流程

### 检测流程

```
开始测试
    ↓
检查 AI 后端是否运行
    ↓
    ├─ 是 → 继续测试
    │
    └─ 否 → 自动启动
           ↓
       检查依赖
           ↓
       安装缺失包
           ↓
       启动服务
           ↓
       等待就绪 (最多30秒)
           ↓
       验证功能
           ↓
       继续测试
```

### 启动检查

自动启动脚本会检查：
- ✅ Python 环境
- ✅ 依赖包 (fastapi, uvicorn, google-generativeai, etc.)
- ✅ 环境变量 (GEMINI_API_KEY)
- ✅ 节点文件 (n8n-all-nodes.json, n8n-langchain-nodes.json)
- ✅ 端口可用性 (8020)

---

## 📈 测试报告

### 自动生成

测试完成后自动生成：
```
n8n_ai_e2e_test_report.json
```

### 报告内容

```json
{
  "timestamp": "2024-12-07 16:30:00",
  "summary": {
    "total": 8,
    "passed": 8,
    "failed": 0,
    "success_rate": 100.0
  },
  "results": [
    {
      "test": "n8n 主页访问",
      "status": "PASS",
      "details": "HTTP 200"
    },
    ...
  ]
}
```

---

## 🐛 故障排查

### 问题 1: 自动启动失败

**检查:**
```bash
# 手动运行启动脚本查看详细错误
python auto_start_ai_backend.py
```

**常见原因:**
- GEMINI_API_KEY 未设置
- 依赖包缺失
- 端口 8020 被占用

---

### 问题 2: 服务启动但测试失败

**检查:**
```bash
# 1. 验证服务
curl http://localhost:8020/health

# 2. 查看 API 文档
# 浏览器打开: http://localhost:8020/docs

# 3. 手动测试 API
curl -X POST http://localhost:8020/api/v2/generate-workflow \
  -H "Content-Type: application/json" \
  -d '{"prompt": "创建一个简单的工作流"}'
```

---

### 问题 3: Gemini API 错误

**解决:**
```bash
# 1. 验证 API Key
echo %GEMINI_API_KEY%

# 2. 测试 API Key
# 访问: https://aistudio.google.com/app/apikey

# 3. 重新设置
set GEMINI_API_KEY=your_correct_key_here

# 4. 重启服务
# 关闭 AI 后端窗口，重新运行测试
```

---

## 🎯 推荐配置

### 开发/测试环境

```bash
# 使用一键测试脚本
完整测试n8n_AI.bat

# 优点:
# - 最简单
# - 自动启动
# - 实时查看日志
# - 方便调试
```

### 生产环境

```bash
# 使用 Docker Compose
docker-compose -f docker-compose-with-ai.yml up -d

# 优点:
# - 容器化
# - 自动重启
# - 健康检查
# - 易于管理
```

---

## 📝 配置示例

### 最小配置

只需设置一个环境变量：
```bash
set GEMINI_API_KEY=your_api_key_here
```

### 完整配置

创建 `.env` 文件：
```bash
# Gemini API
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.0-flash-exp

# n8n API
N8N_API=http://localhost:5679/api/v1

# 服务配置
PORT=8020
HOST=0.0.0.0

# 日志级别
LOG_LEVEL=INFO
```

---

## ✅ 验证安装

### 快速验证

```bash
# 1. 运行一键测试
完整测试n8n_AI.bat

# 2. 查看结果
# 应该看到:
# - AI 后端自动启动
# - 所有测试通过
# - 成功率 100%
```

### 详细验证

```bash
# 1. 检查 n8n
curl http://localhost:5679

# 2. 检查 AI 后端
curl http://localhost:8020/health

# 3. 测试工作流生成
curl -X POST http://localhost:8020/api/v2/generate-workflow \
  -H "Content-Type: application/json" \
  -d '{"prompt": "创建一个发送邮件的工作流"}'

# 4. 查看 API 文档
# 浏览器: http://localhost:8020/docs
```

---

## 🎉 使用场景

### 场景 1: 日常开发

```bash
# 每天开始工作时
完整测试n8n_AI.bat

# 自动:
# - 启动 AI 后端
# - 验证所有功能
# - 确保系统正常
```

### 场景 2: 功能测试

```bash
# 修改代码后
python test_n8n_ai_e2e.py

# 自动:
# - 检测服务状态
# - 必要时启动服务
# - 运行完整测试
# - 生成测试报告
```

### 场景 3: 持续集成

```yaml
# CI/CD 配置
steps:
  - name: Setup
    run: |
      pip install -r requirements-ai-backend.txt
      
  - name: Start Services
    run: |
      python auto_start_ai_backend.py
      
  - name: Run Tests
    run: |
      python test_n8n_ai_e2e.py
      
  - name: Upload Report
    uses: actions/upload-artifact@v2
    with:
      name: test-report
      path: n8n_ai_e2e_test_report.json
```

---

## 📚 相关文档

- **`自动启动配置指南.md`** - 详细配置说明
- **`n8n_AI测试指南.md`** - 测试步骤和标准
- **`官方流程对比总结.md`** - 与官方流程对比
- **`README-n8n_AI完整版.md`** - 完整功能说明

---

## 🔄 更新日志

### v2.1.0 (2024-12-07)

**新功能:**
- ✅ 自动启动 AI 后端
- ✅ 智能依赖检查
- ✅ 自动安装缺失包
- ✅ 服务健康验证
- ✅ Docker Compose 支持

**改进:**
- ✅ 测试脚本集成自动启动
- ✅ 一键测试脚本
- ✅ 详细的启动日志
- ✅ 更好的错误提示

---

## 🎯 总结

### 现在你可以:

✅ **一键启动** - 无需手动启动服务  
✅ **自动测试** - 运行测试自动启动后端  
✅ **智能检测** - 自动检查和修复问题  
✅ **完整报告** - 自动生成测试报告  
✅ **生产就绪** - Docker Compose 支持  

### 立即开始:

```bash
# 1. 设置 API Key
set GEMINI_API_KEY=your_key_here

# 2. 运行测试
完整测试n8n_AI.bat

# 3. 开始使用
# 访问: http://localhost:5679
```

**就这么简单！** 🚀

---

**文档版本**: 2.1.0  
**更新时间**: 2024-12-07  
**状态**: ✅ 自动启动已实现

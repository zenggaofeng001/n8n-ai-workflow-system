# 📋 复制这个完整的脚本到 Tampermonkey

**重要提示**：请完整复制下面的脚本内容，包括第一行到最后一行！

---

## 🎯 完整脚本内容

打开下面的文件，**全选复制**：

```
h:\n8ngongzuoliu\n8n-ai-integration.user.js
```

或者，您可以：

1. 用记事本打开这个文件
2. 按 **Ctrl+A**（全选）
3. 按 **Ctrl+C**（复制）
4. 打开 **Tampermonkey 管理面板**
5. 编辑脚本 "n8n AI Assistant - 完整版"
6. **Ctrl+A**（全选旧内容）
7. **Ctrl+V**（粘贴新内容）
8. **Ctrl+S**（保存）

---

## 🔑 关键检查点

保存到 Tampermonkey 后，请确认以下内容：

### 1. 脚本头部（第 1-13 行）
```javascript
// ==UserScript==
// @name         n8n AI Assistant - 完整版
// @namespace    http://tampermonkey.net/
// @version      2.0
// @description  在 n8n 中集成 AI 助手，实现创建、删除、调试工作流等完整功能
// @author       You
// @match        http://localhost:5679/*
// @match        http://127.0.0.1:5679/*
// @grant        GM_xmlhttpRequest
// @grant        GM_addStyle
// @connect      localhost
// @run-at       document-end
// ==/UserScript==
```

### 2. N8N_API_KEY 配置（第 25 行）
```javascript
N8N_API_KEY: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MTI2NzY4LCJleHAiOjE3Njc2NzU2MDB9.O6eCtdUg-4Ye6sSglHW4RubO6aKNlj_-pm4hzlzxniU'
```

**检查**：
- ✅ 单引号包裹
- ✅ 以 `eyJ` 开头
- ✅ 以 `niU` 结尾
- ✅ 包含两个点 `.`

### 3. 只读字段删除（第 702-709 行）
```javascript
// 移除只读字段
const workflowToSend = { ...workflow };
delete workflowToSend.active;      // active 是只读字段
delete workflowToSend.id;          // id 由 n8n 生成
delete workflowToSend.createdAt;   // 创建时间由 n8n 生成
delete workflowToSend.updatedAt;   // 更新时间由 n8n 生成
delete workflowToSend.tags;        // tags 是只读字段
delete workflowToSend.settings;    // settings 可能包含只读字段
```

---

## ⚠️ 常见错误

### 错误 1：复制不完整
- ❌ 只复制了部分内容
- ✅ 必须从第 1 行复制到最后一行

### 错误 2：密钥被截断
- ❌ 密钥只有部分
- ✅ 完整密钥应该有 200+ 字符

### 错误 3：没有保存
- ❌ 粘贴后没按 Ctrl+S
- ✅ 必须保存后才生效

### 错误 4：没有刷新页面
- ❌ 更新脚本后没刷新 n8n
- ✅ 必须按 Ctrl+F5 强制刷新

---

## ✅ 验证步骤

### 1. Tampermonkey 中查看
- 打开脚本编辑器
- 搜索 `N8N_API_KEY`（Ctrl+F）
- 应该看到完整的密钥

### 2. 浏览器控制台查看
- 打开 n8n 页面
- 按 F12 打开开发者工具
- 切换到 Console 标签
- 输入：`CONFIG.N8N_API_KEY`
- 应该显示密钥（如果脚本正确加载）

### 3. 测试功能
- 刷新 n8n 页面
- 点击 AI 助手
- 尝试创建工作流
- 不应再出现 "X-N8N-API-KEY header required" 错误

---

## 🆘 如果仍然失败

请截图以下内容：

1. Tampermonkey 编辑器中第 25 行附近的内容
2. 浏览器控制台的任何错误消息
3. AI 助手显示的错误

这样我才能准确诊断问题！

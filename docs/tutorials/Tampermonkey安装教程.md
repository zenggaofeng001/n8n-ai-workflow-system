# 🔧 Tampermonkey 安装和使用教程

## 第一步：安装 Tampermonkey 扩展

### Chrome / Edge 浏览器

1. **打开扩展商店**
   - Chrome: 访问 https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo
   - Edge: 访问 https://microsoftedge.microsoft.com/addons/detail/tampermonkey/iikmkjmpaadaobahmlepeloendndfphd

2. **点击"添加到 Chrome"或"获取"按钮**

3. **确认安装**
   - 弹出窗口点击"添加扩展程序"

4. **验证安装**
   - 浏览器右上角会出现 Tampermonkey 图标 (一个黑色方块图标)

### Firefox 浏览器

1. 访问 https://addons.mozilla.org/firefox/addon/tampermonkey/
2. 点击"添加到 Firefox"
3. 确认安装

---

## 第二步：添加 n8n 控制面板脚本

### 方法 1: 通过 Tampermonkey 管理面板（推荐）

1. **打开 Tampermonkey 管理面板**
   - 点击浏览器右上角的 Tampermonkey 图标
   - 选择"管理面板"（Dashboard）

2. **创建新脚本**
   - 点击左侧的 "+" 号按钮（或点击"已安装脚本"标签页的"+"）
   - 会打开一个编辑器页面

3. **复制脚本内容**
   - 打开项目文件 `n8n-control-panel.user.js`
   - 全选并复制所有内容（Ctrl+A, Ctrl+C）

4. **粘贴脚本**
   - 在 Tampermonkey 编辑器中，删除默认内容
   - 粘贴刚才复制的脚本内容（Ctrl+V）

5. **保存脚本**
   - 点击左上角的"文件" → "保存"
   - 或直接按 Ctrl+S

6. **确认脚本已启用**
   - 返回管理面板
   - 确认"n8n 智能控制面板"脚本旁边的开关是绿色（已启用）

### 方法 2: 直接从文件安装

1. **打开脚本文件**
   - 在文件管理器中找到 `n8n-control-panel.user.js`
   - 直接拖拽到浏览器窗口

2. **确认安装**
   - Tampermonkey 会自动识别并弹出安装页面
   - 点击"安装"按钮

---

## 第三步：使用控制面板

### 1. 打开 n8n

在浏览器中访问：http://localhost:5679

### 2. 验证脚本已加载

- 打开浏览器控制台（按 F12）
- 在 Console 标签中应该能看到：
  ```
  ✅ n8n 控制面板已加载！按 Ctrl+Shift+M 打开
  ```

### 3. 打开控制面板

按下快捷键：**Ctrl + Shift + M**

（Mac 用户按：**Cmd + Shift + M**）

### 4. 控制面板功能

面板打开后，你会看到：

- **📊 统计信息**
  - Docker 容器总数
  - 运行中的容器数量

- **🚀 快速操作按钮**
  - 🔄 重启 n8n
  - 🤖 Gemini 服务
  - 🔍 刷新状态
  - 📚 查看文档

- **🐳 容器状态列表**
  - 显示前 10 个容器的详细信息
  - 实时状态指示（运行中/已停止）

### 5. 关闭控制面板

- 按 **Esc** 键
- 或点击面板右上角的"关闭"按钮
- 或再次按 **Ctrl + Shift + M**

---

## 🎯 快速测试

### 测试 1: 验证 Tampermonkey 已安装

```
1. 打开任意网页
2. 点击浏览器右上角的 Tampermonkey 图标
3. 应该能看到菜单弹出
```

### 测试 2: 验证脚本已安装

```
1. 点击 Tampermonkey 图标
2. 选择"管理面板"
3. 应该能看到"n8n 智能控制面板"脚本
4. 确认状态为"已启用"
```

### 测试 3: 验证控制面板工作

```
1. 访问 http://localhost:5679
2. 按 F12 打开控制台
3. 查看是否有"n8n 控制面板已加载"的消息
4. 按 Ctrl+Shift+M
5. 应该能看到控制面板弹出
```

---

## 🐛 常见问题

### Q1: 找不到 Tampermonkey 图标

**解决方法：**
- 点击浏览器右上角的"扩展"图标（拼图图标）
- 找到 Tampermonkey 并点击"固定"图标
- Tampermonkey 图标会显示在工具栏上

### Q2: 脚本没有自动运行

**解决方法：**
1. 打开 Tampermonkey 管理面板
2. 检查脚本是否已启用（开关应该是绿色）
3. 检查脚本的 @match 规则是否正确：
   ```javascript
   // @match        http://localhost:5679/*
   ```
4. 刷新 n8n 页面（Ctrl+F5 强制刷新）

### Q3: 按 Ctrl+Shift+M 没反应

**解决方法：**
1. 打开浏览器控制台（F12）
2. 查看是否有错误消息
3. 确认脚本已加载（应该有"n8n 控制面板已加载"消息）
4. 尝试刷新页面

### Q4: 控制面板显示"无法连接到 Docker API"

**解决方法：**
1. 确认 Docker API 代理服务正在运行：
   ```bash
   curl http://localhost:8888/health
   ```
2. 如果没有运行，启动它：
   ```bash
   python docker-api-proxy.py
   ```

### Q5: 想要修改快捷键

**解决方法：**
1. 打开 Tampermonkey 管理面板
2. 点击"n8n 智能控制面板"脚本
3. 找到这段代码：
   ```javascript
   if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key === 'M') {
   ```
4. 修改 `'M'` 为其他按键，例如 `'K'`
5. 保存脚本

---

## 📸 截图指南

### Tampermonkey 图标位置
```
浏览器工具栏: [地址栏] [书签] [扩展] → [🔲 Tampermonkey]
```

### 管理面板界面
```
┌─────────────────────────────────────┐
│ Tampermonkey 管理面板               │
├─────────────────────────────────────┤
│ 已安装脚本                          │
│                                     │
│ ✅ n8n 智能控制面板        [开关]   │
│    版本: 1.0                        │
│    更新: 今天                       │
│                                     │
│ [+] 新建脚本                        │
└─────────────────────────────────────┘
```

### 控制面板界面
```
┌─────────────────────────────────────┐
│ 🎛️ n8n 智能控制中心    [关闭 (Esc)]│
├─────────────────────────────────────┤
│ Docker 容器: 14    运行中: 14       │
│                                     │
│ [🔄 重启 n8n]  [🤖 Gemini 服务]    │
│ [🔍 刷新状态]  [📚 查看文档]       │
│                                     │
│ 🐳 Docker 容器状态                  │
│ ● n8n-setup-n8n-1      [运行中]    │
│ ● gemini-agent-service [运行中]    │
│ ...                                 │
└─────────────────────────────────────┘
```

---

## 🎓 进阶使用

### 自定义面板样式

编辑脚本中的 CSS 部分来修改面板外观：

```javascript
panel.style.cssText = `
    position: fixed;
    top: 50%;
    left: 50%;
    width: 800px;  // 修改宽度
    background: #1e293b;  // 修改背景色
    ...
`;
```

### 添加新功能

在 `window.n8nPanel` 对象中添加新的操作函数：

```javascript
window.n8nPanel = {
    // 现有功能...
    
    // 添加新功能
    myCustomAction: async () => {
        // 你的代码
    }
};
```

---

## 📞 需要帮助？

如果遇到问题：

1. 查看浏览器控制台的错误信息（F12）
2. 检查 Docker API 代理服务日志
3. 访问测试页面：http://localhost:3000/test-panel.html
4. 查看 README.md 中的故障排除部分

---

## ✅ 安装完成检查清单

- [ ] Tampermonkey 扩展已安装
- [ ] Tampermonkey 图标显示在工具栏
- [ ] n8n 控制面板脚本已添加
- [ ] 脚本状态为"已启用"
- [ ] Docker API 代理服务正在运行（端口 8888）
- [ ] 访问 n8n (http://localhost:5679)
- [ ] 按 Ctrl+Shift+M 能打开控制面板
- [ ] 控制面板能正常显示容器信息

全部完成后，你就可以开始使用了！🎉

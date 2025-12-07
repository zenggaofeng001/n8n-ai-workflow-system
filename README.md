# 🎛️ n8n 智能管理系统

一个集成 **React 文档展示 + n8n 工作流引擎 + Docker 容器管理** 的三位一体智能管理平台。

## 🏗️ 系统架构（三位一体）

```
┌─────────────────────────────────────────────────────┐
│           React 文档展示层（前端）                    │
│    - MCP 工具文档                                    │
│    - 工作流使用指南                                  │
│    - 系统配置说明                                    │
└────────────────┬────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
┌───────▼──────┐  ┌──────▼────────┐
│  n8n 工作流  │  │ Docker 容器   │
│   引擎       │◄─┤   管理        │
│  (5679)      │  │  (8888)       │
└──────────────┘  └───────────────┘
```

## ✨ 核心功能

### 1. 📚 React 文档展示系统
- MCP 工具完整文档
- n8n 工作流使用指南
- 系统配置和最佳实践
- 现代化 UI 界面

### 2. 🔄 n8n 工作流引擎
- 可视化工作流编辑
- 自动化任务执行
- 集成 500+ 节点
- AI Agent 支持

### 3. 🐳 Docker 容器管理
- 实时容器状态监控
- 快捷容器操作（启动/停止/重启）
- Docker API 代理服务
- 容器网络管理

### 4. 🎛️ 智能控制面板
- Tampermonkey 浏览器插件
- 按 `Ctrl+Shift+M` 快速调出
- 集成 Docker 管理
- n8n 快捷操作

## 🚀 快速开始

### 环境要求

- **Node.js** 16.x+ （前端文档系统）
- **Docker Desktop** （容器管理）
- **Python 3.8+** （Docker API 代理）
- **浏览器** Chrome/Edge（Tampermonkey 支持）

### 安装步骤

#### 1. 前端文档系统

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev
# 访问 http://localhost:3000
```

#### 2. Docker API 代理

```bash
# 安装 Python 依赖
pip install -r requirements-proxy.txt

# 启动代理服务
python docker-api-proxy.py
# 运行在 http://localhost:8888
```

#### 3. n8n 工作流引擎

```bash
# 使用 Docker 启动 n8n
docker run -it --rm \
  --name n8n \
  -p 5679:5678 \
  -v ~/.n8n:/home/node/.n8n \
  n8nio/n8n

# 访问 http://localhost:5679
```

#### 4. 智能控制面板（可选）

1. 安装 [Tampermonkey](https://www.tampermonkey.net/)
2. 导入 `n8n-control-panel.user.js`
3. 访问 n8n 界面
4. 按 `Ctrl+Shift+M` 打开控制面板

## 📦 项目结构

```
n8ngongzuoliu/
├── 📱 前端文档系统
│   ├── components/          # 17个 React 组件
│   ├── App.tsx             # 主应用
│   ├── index.html          # 入口页面
│   ├── vite.config.ts      # Vite 配置
│   └── package.json
│
├── 🐳 Docker 管理
│   ├── docker-api-proxy.py # API 代理服务
│   └── requirements-proxy.txt
│
├── 🎛️ 控制面板
│   ├── n8n-control-panel.user.js  # Tampermonkey 脚本
│   ├── n8n-ai-assistant.user.js   # AI 助手
│   └── test-panel.html            # 测试页面
│
├── 📚 文档
│   ├── 安装说明.md
│   ├── 快速开始.md
│   ├── 系统架构说明.md
│   └── docs/tutorials/
│
└── 🔧 工具脚本（可选）
    └── （各种 Python 辅助脚本）
```

## 🎯 核心服务端口

| 服务 | 端口 | 说明 |
|------|------|------|
| 📚 文档系统 | 3000 | React 前端界面 |
| 🔄 n8n 引擎 | 5679 | 工作流编辑器 |
| 🐳 Docker API | 8888 | 容器管理代理 |

## 🔑 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Ctrl+Shift+M` | 打开/关闭控制面板 |
| `Esc` | 关闭控制面板 |

## 💡 使用场景

### 场景 1: 查看 n8n 文档
→ 访问 http://localhost:3000

### 场景 2: 创建工作流
→ 访问 http://localhost:5679

### 场景 3: 管理 Docker 容器
→ 在 n8n 界面按 `Ctrl+Shift+M`

### 场景 4: 重启 n8n 服务
→ 控制面板 → 点击 "🔄 重启 n8n"

## 📖 详细文档

- [安装说明](./安装说明.md) - 详细安装和配置
- [快速开始](./快速开始.md) - 快速上手指南
- [系统架构](./系统架构说明.md) - 技术架构详解
- [Tampermonkey 教程](./docs/tutorials/Tampermonkey安装教程.md) - 浏览器插件安装

## 🛠️ 技术栈

### 前端
- React 18.2
- TypeScript 5.0
- Vite 5.0

### 后端
- Python 3.x
- Flask + Flask-CORS
- Docker SDK

### 基础设施
- Docker (n8n 容器)
- Tampermonkey (浏览器扩展)

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

## 📝 许可证

MIT License

---

**版本**: 2.0.0  
**最后更新**: 2025-12-06  
**架构**: React + n8n + Docker 三位一体

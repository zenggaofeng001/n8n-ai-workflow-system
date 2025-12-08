# GitHub 仓库连接指南

## 方法 1：使用一键脚本（推荐）

1. **编辑 `connect_github.bat` 文件**
   - 打开 `h:\n8ngongzuoliu\connect_github.bat`
   - 将第7行的 URL 替换为您的 GitHub 仓库地址
   - 保存文件

2. **双击运行 `connect_github.bat`**

## 方法 2：手动命令行

打开命令行（在 `h:\n8ngongzuoliu` 目录）：

```bash
# 1. 添加远程仓库
git remote add origin https://github.com/您的用户名/仓库名.git

# 2. 推送代码
git push -u origin main
```

## 方法 3：VS Code 图形界面

1. 在 VS Code 中，点击左侧的"源代码管理"图标
2. 点击"..."（更多操作）
3. 选择"远程" → "添加远程存储库"
4. 输入 GitHub 仓库 URL
5. 点击"发布分支"

---

## 创建 GitHub 仓库步骤

如果还没创建仓库：

1. 访问 https://github.com/new
2. 仓库名称：`n8n-ai-workflow-system`
3. 描述：`n8n AI 工作流智能管理系统`
4. 选择 Private 或 Public
5. **不要**勾选 "Initialize with README"
6. 点击 "Create repository"
7. 复制显示的 HTTPS URL

---

## 验证连接

```bash
git remote -v
```

应该显示：
```
origin  https://github.com/您的用户名/仓库名.git (fetch)
origin  https://github.com/您的用户名/仓库名.git (push)
```

## 后续提交流程

```bash
# 1. 查看更改
git status

# 2. 添加文件
git add .

# 3. 提交
git commit -m "更新说明"

# 4. 推送
git push
```

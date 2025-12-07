#!/usr/bin/env python3
"""
直接通过 Docker 检查 n8n 节点
"""

import subprocess
import json
import re

CONTAINER_NAME = "n8n-setup-n8n-1"

def run_docker_cmd(cmd):
    """执行 Docker 命令"""
    try:
        result = subprocess.run(
            ["docker", "exec", CONTAINER_NAME] + cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def main():
    print("=" * 70)
    print("🔍 检查 n8n LangChain/AI 节点")
    print("=" * 70)
    print()
    
    # 1. 检查 n8n 版本
    print("1️⃣ n8n 版本:")
    success, stdout, stderr = run_docker_cmd(["n8n", "--version"])
    if success:
        print(f"   ✅ {stdout.strip()}")
    else:
        print(f"   ❌ 无法获取版本")
    print()
    
    # 2. 检查环境变量
    print("2️⃣ 相关环境变量:")
    env_vars = ["N8N_COMMUNITY_PACKAGES_ENABLED", "N8N_AI_ENABLED", "N8N_LANGCHAIN_ENABLED"]
    for var in env_vars:
        success, stdout, stderr = run_docker_cmd(["printenv", var])
        if success and stdout.strip():
            print(f"   ✅ {var} = {stdout.strip()}")
        else:
            print(f"   ⚠️  {var} = (未设置)")
    print()
    
    # 3. 检查 n8n 安装目录
    print("3️⃣ 检查 n8n 核心模块:")
    success, stdout, stderr = run_docker_cmd([
        "sh", "-c", 
        "ls /usr/local/lib/node_modules/n8n/dist/nodes/ | head -20"
    ])
    if success:
        print("   ✅ n8n 核心节点目录存在")
        if "Ai" in stdout or "AI" in stdout or "OpenAi" in stdout:
            print("   ✅ 发现 AI 相关节点文件")
    print()
    
    # 4. 搜索 AI 相关节点
    print("4️⃣ 搜索 AI/LangChain 节点文件:")
    success, stdout, stderr = run_docker_cmd([
        "sh", "-c",
        "find /usr/local/lib/node_modules/n8n/dist/nodes -name '*[Aa]i*' -o -name '*[Ll]ang*' -o -name '*[Oo]pen[Aa]i*' | head -20"
    ])
    if success and stdout.strip():
        files = stdout.strip().split('\n')
        print(f"   ✅ 找到 {len(files)} 个 AI 相关文件:")
        for f in files[:10]:  # 只显示前10个
            filename = f.split('/')[-1]
            print(f"      • {filename}")
        if len(files) > 10:
            print(f"      ... 还有 {len(files) - 10} 个文件")
    else:
        print("   ⚠️  未找到 AI 节点文件")
    print()
    
    # 5. 检查 package.json 中的依赖
    print("5️⃣ 检查 n8n 依赖包:")
    success, stdout, stderr = run_docker_cmd([
        "sh", "-c",
        "cat /usr/local/lib/node_modules/n8n/package.json | grep -i langchain"
    ])
    if success and stdout.strip():
        print("   ✅ n8n 包含 LangChain 依赖")
        for line in stdout.strip().split('\n')[:5]:
            print(f"      {line.strip()}")
    else:
        print("   ⚠️  未在 package.json 中找到 LangChain")
    print()
    
    # 6. 检查实际的节点类型文件
    print("6️⃣ 检查具体的 AI 节点:")
    ai_nodes = [
        "OpenAi",
        "Agent", 
        "LangChain",
        "ChatOpenAi",
        "Anthropic"
    ]
    
    found_nodes = []
    for node in ai_nodes:
        success, stdout, stderr = run_docker_cmd([
            "sh", "-c",
            f"find /usr/local/lib/node_modules/n8n/dist/nodes -name '*{node}*' -type f"
        ])
        if success and stdout.strip():
            found_nodes.append(node)
            print(f"   ✅ {node} 节点")
    
    if not found_nodes:
        print("   ⚠️  未找到常见的 AI 节点")
    print()
    
    # 总结
    print("=" * 70)
    print("📊 检查总结")
    print("=" * 70)
    print()
    
    if found_nodes:
        print(f"✅ 找到 {len(found_nodes)} 个 AI 节点类型")
        print()
        print("🎯 下一步:")
        print("1. 访问 http://localhost:5679")
        print("2. 创建新工作流")
        print("3. 搜索以下关键词:")
        for node in found_nodes[:5]:
            print(f"   • {node}")
        print()
        print("💡 如果在界面中看不到这些节点，请尝试:")
        print("   docker restart n8n-setup-n8n-1")
    else:
        print("⚠️  未找到 AI 节点")
        print()
        print("可能的原因:")
        print("1. n8n 版本太旧（需要 1.0+）")
        print("2. AI 功能被禁用")
        print("3. 需要升级 n8n")
        print()
        print("建议:")
        print("   docker pull n8nio/n8n:latest")
        print("   docker-compose up -d")
    print()

if __name__ == "__main__":
    main()

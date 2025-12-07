#!/usr/bin/env python3
"""
验证 n8n LangChain 节点安装
检查 Docker 容器中的 LangChain 相关包
"""

import subprocess
import sys
import json

CONTAINER_NAME = "n8n-setup-n8n-1"

def run_docker_command(command):
    """在 Docker 容器中执行命令"""
    try:
        result = subprocess.run(
            ["docker", "exec", CONTAINER_NAME] + command,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def check_container_running():
    """检查容器是否运行"""
    try:
        result = subprocess.run(
            ["docker", "ps", "--filter", f"name={CONTAINER_NAME}", "--format", "{{.Names}}"],
            capture_output=True,
            text=True
        )
        return CONTAINER_NAME in result.stdout
    except Exception as e:
        print(f"❌ 检查容器失败: {e}")
        return False

def check_npm_package(package_name):
    """检查 npm 包是否安装"""
    success, stdout, stderr = run_docker_command(["npm", "list", "-g", package_name])
    return package_name in stdout

def check_n8n_nodes():
    """检查 n8n 可用节点"""
    success, stdout, stderr = run_docker_command(["n8n", "list:workflow"])
    return success

def main():
    print("=" * 60)
    print("🔍 验证 n8n LangChain 节点安装")
    print("=" * 60)
    print()
    
    # 检查容器
    print("1️⃣ 检查 Docker 容器...")
    if not check_container_running():
        print(f"   ❌ 容器 {CONTAINER_NAME} 未运行")
        print(f"   请先启动: docker-compose -f docker-compose-n8n-ai.yml up -d")
        sys.exit(1)
    print(f"   ✅ 容器 {CONTAINER_NAME} 正在运行")
    print()
    
    # 检查 LangChain 相关包
    packages = [
        "@langchain/community",
        "n8n-nodes-langchain",
        "langchain",
        "@langchain/core",
        "@langchain/openai",
        "@langchain/anthropic"
    ]
    
    print("2️⃣ 检查 LangChain 相关包...")
    installed_count = 0
    for package in packages:
        if check_npm_package(package):
            print(f"   ✅ {package}")
            installed_count += 1
        else:
            print(f"   ❌ {package} - 未安装")
    print()
    
    # 检查环境变量
    print("3️⃣ 检查环境变量...")
    env_vars = [
        "N8N_COMMUNITY_PACKAGES_ENABLED",
        "N8N_LANGCHAIN_ENABLED",
        "N8N_AI_ENABLED"
    ]
    
    for var in env_vars:
        success, stdout, stderr = run_docker_command(["printenv", var])
        if success and stdout.strip():
            print(f"   ✅ {var} = {stdout.strip()}")
        else:
            print(f"   ⚠️  {var} - 未设置")
    print()
    
    # 检查 n8n 版本
    print("4️⃣ 检查 n8n 版本...")
    success, stdout, stderr = run_docker_command(["n8n", "version"])
    if success:
        print(f"   ✅ n8n 版本: {stdout.strip()}")
    else:
        print(f"   ❌ 无法获取 n8n 版本")
    print()
    
    # 总结
    print("=" * 60)
    print("📊 安装总结")
    print("=" * 60)
    print(f"已安装包: {installed_count}/{len(packages)}")
    
    if installed_count == len(packages):
        print("✅ 所有 LangChain 包已正确安装！")
        print()
        print("📋 下一步:")
        print("1. 访问 http://localhost:5679")
        print("2. 登录 (admin/admin123)")
        print("3. 创建新工作流并搜索 'langchain' 或 'AI'")
    else:
        print("⚠️  部分包未安装，请运行安装脚本:")
        print("   Windows: install_langchain_nodes.bat")
        print("   Linux/Mac: bash install_langchain_nodes.sh")
    print()

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
检查 n8n 中可用的节点，特别是 LangChain/AI 相关节点
"""

import requests
import json

N8N_URL = "http://localhost:5679"

def check_nodes():
    """检查可用节点"""
    print("=" * 60)
    print("🔍 检查 n8n 可用节点")
    print("=" * 60)
    print()
    
    # 尝试获取节点类型
    try:
        # n8n API 端点
        response = requests.get(f"{N8N_URL}/types/nodes.json", timeout=10)
        
        if response.status_code == 200:
            nodes = response.json()
            
            # 查找 AI/LangChain 相关节点
            ai_keywords = ['ai', 'langchain', 'openai', 'chat', 'agent', 'vector', 'llm', 'anthropic', 'claude']
            
            ai_nodes = []
            for node_name, node_info in nodes.items():
                node_display = node_info.get('displayName', node_name).lower()
                node_desc = node_info.get('description', '').lower()
                
                if any(keyword in node_display or keyword in node_desc for keyword in ai_keywords):
                    ai_nodes.append({
                        'name': node_name,
                        'displayName': node_info.get('displayName', node_name),
                        'description': node_info.get('description', 'N/A')
                    })
            
            if ai_nodes:
                print(f"✅ 找到 {len(ai_nodes)} 个 AI/LangChain 相关节点：")
                print()
                for node in ai_nodes:
                    print(f"📦 {node['displayName']}")
                    print(f"   名称: {node['name']}")
                    print(f"   描述: {node['description'][:80]}...")
                    print()
            else:
                print("⚠️  未找到 AI/LangChain 相关节点")
                print()
                print("可能的原因：")
                print("1. 环境变量未正确配置")
                print("2. 需要重启 n8n 容器")
                print("3. n8n 版本不支持")
        else:
            print(f"❌ 无法访问 n8n API: HTTP {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到 n8n")
        print(f"   请确保 n8n 正在运行: {N8N_URL}")
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    print()
    print("=" * 60)
    print("💡 提示")
    print("=" * 60)
    print()
    print("如果看不到 AI 节点，请尝试：")
    print()
    print("1. 在 n8n 界面中查看")
    print(f"   访问: {N8N_URL}")
    print("   创建新工作流 > 搜索 'AI' 或 'Chat'")
    print()
    print("2. 检查环境变量")
    print("   docker exec n8n-setup-n8n-1 printenv | findstr N8N")
    print()
    print("3. 重启容器")
    print("   docker restart n8n-setup-n8n-1")
    print()

if __name__ == "__main__":
    check_nodes()

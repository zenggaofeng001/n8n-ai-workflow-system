#!/usr/bin/env python3
"""
测试 n8n LangChain 节点是否可用
通过创建一个测试工作流来验证
"""

import requests
import json
import time

N8N_URL = "http://localhost:5679"
N8N_API = f"{N8N_URL}/api/v1"

def check_n8n_health():
    """检查 n8n 是否运行"""
    try:
        response = requests.get(N8N_URL, timeout=5)
        return response.status_code in [200, 302]
    except:
        return False

def get_node_types():
    """获取所有可用的节点类型"""
    try:
        # 尝试访问节点类型端点
        response = requests.get(f"{N8N_URL}/types/nodes.json", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"获取节点类型失败: {e}")
        return None

def search_ai_nodes(nodes):
    """搜索 AI 相关节点"""
    if not nodes:
        return []
    
    ai_keywords = [
        'ai', 'langchain', 'openai', 'chat', 'agent', 
        'llm', 'anthropic', 'claude', 'gpt', 'vector',
        'embedding', 'palm', 'gemini'
    ]
    
    ai_nodes = []
    for node_name, node_info in nodes.items():
        display_name = node_info.get('displayName', '').lower()
        description = node_info.get('description', '').lower()
        
        if any(keyword in display_name or keyword in description or keyword in node_name.lower() 
               for keyword in ai_keywords):
            ai_nodes.append({
                'name': node_name,
                'displayName': node_info.get('displayName', node_name),
                'description': node_info.get('description', 'N/A')[:100],
                'group': node_info.get('group', [])
            })
    
    return ai_nodes

def main():
    print("=" * 80)
    print("🔍 n8n LangChain/AI 节点可用性测试")
    print("=" * 80)
    print()
    
    # 1. 检查 n8n 是否运行
    print("1️⃣ 检查 n8n 服务...")
    if check_n8n_health():
        print(f"   ✅ n8n 正在运行: {N8N_URL}")
    else:
        print(f"   ❌ 无法访问 n8n: {N8N_URL}")
        print("   请确保容器正在运行: docker ps | findstr n8n")
        return
    print()
    
    # 2. 获取节点类型
    print("2️⃣ 获取可用节点...")
    nodes = get_node_types()
    
    if nodes:
        print(f"   ✅ 成功获取节点信息 (共 {len(nodes)} 个节点)")
    else:
        print("   ⚠️  无法获取节点信息")
        print()
        print("   这可能是因为:")
        print("   • n8n 需要登录才能访问 API")
        print("   • API 端点路径已更改")
        print()
        print("   请手动检查:")
        print(f"   1. 访问 {N8N_URL}")
        print("   2. 创建新工作流")
        print("   3. 搜索 'AI' 或 'OpenAI'")
        return
    print()
    
    # 3. 搜索 AI 节点
    print("3️⃣ 搜索 AI/LangChain 节点...")
    ai_nodes = search_ai_nodes(nodes)
    
    if ai_nodes:
        print(f"   ✅ 找到 {len(ai_nodes)} 个 AI/LangChain 相关节点")
        print()
        
        # 按类别分组
        categories = {}
        for node in ai_nodes:
            groups = node.get('group', ['其他'])
            for group in groups:
                if group not in categories:
                    categories[group] = []
                categories[group].append(node)
        
        # 显示节点
        for category, nodes_list in sorted(categories.items()):
            print(f"   📁 {category}:")
            for node in nodes_list[:5]:  # 每个类别最多显示5个
                print(f"      • {node['displayName']}")
                print(f"        {node['description']}")
            if len(nodes_list) > 5:
                print(f"      ... 还有 {len(nodes_list) - 5} 个节点")
            print()
        
        # 列出所有 AI 节点名称
        print("   🎯 可用的 AI 节点包括:")
        for node in sorted(ai_nodes, key=lambda x: x['displayName'])[:20]:
            print(f"      • {node['displayName']}")
        if len(ai_nodes) > 20:
            print(f"      ... 还有 {len(ai_nodes) - 20} 个节点")
        
    else:
        print("   ❌ 未找到 AI/LangChain 节点")
        print()
        print("   可能的原因:")
        print("   1. n8n 版本不支持 AI 节点")
        print("   2. AI 功能被禁用")
        print("   3. 需要安装社区节点")
    
    print()
    print("=" * 80)
    print("📊 测试总结")
    print("=" * 80)
    print()
    
    if ai_nodes:
        print("✅ LangChain/AI 节点可用！")
        print()
        print("🎯 快速开始:")
        print(f"1. 访问 {N8N_URL}")
        print("2. 创建新工作流 (New Workflow)")
        print("3. 点击 + 添加节点")
        print("4. 搜索以下节点:")
        print("   • OpenAI")
        print("   • AI Agent")
        print("   • Chat Model")
        print("   • Vector Store")
        print()
        print("💡 提示: 使用这些节点前需要配置 API 密钥")
        print("   Settings > Credentials > Add Credential")
    else:
        print("⚠️  未检测到 LangChain/AI 节点")
        print()
        print("建议:")
        print("1. 手动在 n8n 界面中检查")
        print("2. 升级到最新版本: docker pull n8nio/n8n:latest")
        print("3. 查看文档: 完整安装LangChain.md")
    print()

if __name__ == "__main__":
    main()

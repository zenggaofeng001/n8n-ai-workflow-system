#!/usr/bin/env python3
"""
快速节点检查工具 - 简化版
检测工作流中的失效节点
"""

import json
import requests
import sys
from pathlib import Path

def get_available_nodes(n8n_url='http://localhost:5679'):
    """获取可用节点列表"""
    try:
        response = requests.get(f'{n8n_url}/types/nodes.json', timeout=10)
        if response.status_code == 200:
            data = response.json()
            nodes = set()
            
            if isinstance(data, list):
                for node in data:
                    if 'name' in node:
                        nodes.add(node['name'])
            elif isinstance(data, dict):
                nodes = set(data.keys())
            
            return nodes
        else:
            print(f"❌ 无法连接 n8n (HTTP {response.status_code})")
            return set()
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        print("请确保 n8n 正在运行 (http://localhost:5679)")
        return set()

def check_workflow_file(file_path, available_nodes):
    """检查单个工作流文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            workflow = json.load(f)
        
        workflow_name = workflow.get('name', file_path.name)
        nodes = workflow.get('nodes', [])
        
        print(f"\n📋 工作流: {workflow_name}")
        print(f"   文件: {file_path}")
        print(f"   节点数: {len(nodes)}")
        
        invalid_nodes = []
        
        for node in nodes:
            node_type = node.get('type', '')
            node_name = node.get('name', '')
            
            if node_type and node_type not in available_nodes:
                invalid_nodes.append({
                    'name': node_name,
                    'type': node_type
                })
        
        if invalid_nodes:
            print(f"   ❌ 发现 {len(invalid_nodes)} 个失效节点:")
            for invalid in invalid_nodes:
                print(f"      - {invalid['name']} ({invalid['type']})")
        else:
            print(f"   ✅ 所有节点都有效")
        
        return len(invalid_nodes)
    
    except Exception as e:
        print(f"   ❌ 读取失败: {e}")
        return 0

def main():
    print("=" * 60)
    print("🔍 n8n 节点快速检查工具")
    print("=" * 60)
    
    # 1. 获取可用节点
    print("\n[1/2] 连接 n8n 获取可用节点...")
    available_nodes = get_available_nodes()
    
    if not available_nodes:
        print("\n❌ 无法获取节点列表，请检查:")
        print("   1. n8n 是否正在运行")
        print("   2. 地址是否正确 (默认: http://localhost:5679)")
        sys.exit(1)
    
    print(f"✅ 获取到 {len(available_nodes)} 个可用节点")
    
    # 2. 检查工作流
    print("\n[2/2] 检查工作流文件...")
    
    # 查找工作流文件
    workflow_files = []
    
    # 检查常见位置
    search_paths = [
        Path('.'),
        Path('workflows'),
        Path('generated_workflows')
    ]
    
    for search_path in search_paths:
        if search_path.exists():
            workflow_files.extend(search_path.glob('*.json'))
    
    if not workflow_files:
        print("❌ 未找到工作流文件")
        print("请将工作流 JSON 文件放在当前目录或 workflows 目录")
        sys.exit(1)
    
    print(f"找到 {len(workflow_files)} 个工作流文件")
    
    # 检查每个文件
    total_invalid = 0
    
    for file_path in workflow_files:
        invalid_count = check_workflow_file(file_path, available_nodes)
        total_invalid += invalid_count
    
    # 总结
    print("\n" + "=" * 60)
    print("检查完成")
    print("=" * 60)
    print(f"总工作流: {len(workflow_files)}")
    print(f"失效节点: {total_invalid}")
    
    if total_invalid > 0:
        print("\n⚠️  发现失效节点，建议:")
        print("   1. 运行完整验证工具: python node_validator.py")
        print("   2. 或手动在 n8n 中替换失效节点")
    else:
        print("\n✅ 所有节点都有效！")
    
    print("=" * 60)

if __name__ == '__main__':
    main()

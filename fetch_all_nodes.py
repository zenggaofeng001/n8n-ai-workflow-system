"""
从 n8n 官方获取完整的 535+ 节点信息
"""

import requests
import json
import os
from typing import Dict, List
import time

class N8nNodesFetcher:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        
        # n8n 官方资源
        self.sources = {
            # n8n 官方节点注册表
            "npm_registry": "https://registry.npmjs.org/n8n/latest",
            # n8n GitHub 仓库
            "github_api": "https://api.github.com/repos/n8n-io/n8n",
            # n8n 官方文档
            "docs_api": "https://docs.n8n.io/integrations/builtin/",
        }
        
    def fetch_from_npm(self) -> Dict:
        """从 NPM 获取 n8n 包信息"""
        print("🔍 从 NPM 获取节点信息...")
        
        try:
            response = requests.get(self.sources["npm_registry"], timeout=10)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ NPM 数据获取成功")
                return data
        except Exception as e:
            print(f"❌ NPM 获取失败: {e}")
        
        return {}
    
    def fetch_from_github(self) -> List[Dict]:
        """从 GitHub 获取节点列表"""
        print("🔍 从 GitHub 获取节点信息...")
        
        nodes = []
        
        try:
            # 获取 n8n 仓库的节点目录
            url = "https://api.github.com/repos/n8n-io/n8n/contents/packages/nodes-base/nodes"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                contents = response.json()
                print(f"✅ 找到 {len(contents)} 个节点目录")
                
                for item in contents[:50]:  # 先获取前50个测试
                    if item['type'] == 'dir':
                        node_name = item['name']
                        nodes.append({
                            'name': f'n8n-nodes-base.{node_name}',
                            'displayName': node_name,
                            'source': 'github'
                        })
                
        except Exception as e:
            print(f"❌ GitHub 获取失败: {e}")
        
        return nodes
    
    def fetch_from_local_n8n(self) -> List[Dict]:
        """从本地 n8n 实例获取节点"""
        print("🔍 从本地 n8n 实例获取节点...")
        
        nodes = []
        
        try:
            # 尝试连接本地 n8n
            response = requests.get(
                "http://localhost:5678/types/nodes.json",
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 从本地 n8n 获取到 {len(data)} 个节点")
                return data
                
        except Exception as e:
            print(f"⚠️  本地 n8n 未运行或无法访问: {e}")
        
        return nodes
    
    def fetch_community_nodes(self) -> List[Dict]:
        """从 NPM 搜索社区节点"""
        print("🔍 搜索社区节点...")
        
        nodes = []
        
        try:
            # 搜索 n8n-nodes- 开头的包
            url = "https://registry.npmjs.org/-/v1/search"
            params = {
                "text": "n8n-nodes-",
                "size": 100
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                packages = data.get('objects', [])
                
                for pkg in packages:
                    package_info = pkg.get('package', {})
                    nodes.append({
                        'name': package_info.get('name'),
                        'displayName': package_info.get('name'),
                        'description': package_info.get('description', ''),
                        'version': package_info.get('version'),
                        'source': 'community'
                    })
                
                print(f"✅ 找到 {len(nodes)} 个社区节点")
                
        except Exception as e:
            print(f"❌ 社区节点搜索失败: {e}")
        
        return nodes
    
    def build_complete_node_list(self) -> List[Dict]:
        """构建完整的节点列表"""
        print("\n" + "="*60)
        print("🚀 开始构建完整节点列表")
        print("="*60 + "\n")
        
        all_nodes = []
        
        # 1. 从本地 n8n 获取（最准确）
        local_nodes = self.fetch_from_local_n8n()
        if local_nodes:
            all_nodes.extend(local_nodes)
            print(f"📊 本地节点: {len(local_nodes)}")
        
        # 2. 从 GitHub 获取
        github_nodes = self.fetch_from_github()
        all_nodes.extend(github_nodes)
        print(f"📊 GitHub 节点: {len(github_nodes)}")
        
        # 3. 从社区获取
        community_nodes = self.fetch_community_nodes()
        all_nodes.extend(community_nodes)
        print(f"📊 社区节点: {len(community_nodes)}")
        
        # 去重
        unique_nodes = {}
        for node in all_nodes:
            node_name = node.get('name', '')
            if node_name and node_name not in unique_nodes:
                unique_nodes[node_name] = node
        
        print(f"\n✅ 总计: {len(unique_nodes)} 个唯一节点")
        
        return list(unique_nodes.values())
    
    def save_nodes(self, nodes: List[Dict]):
        """保存节点信息"""
        output_file = f"{self.base_dir}/official_nodes/all_nodes_complete.json"
        
        data = {
            "last_updated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "total_nodes": len(nodes),
            "nodes": {}
        }
        
        for node in nodes:
            node_name = node.get('name', '')
            data['nodes'][node_name] = node
        
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 节点信息已保存到: {output_file}")
    
    def run(self):
        """执行完整流程"""
        nodes = self.build_complete_node_list()
        self.save_nodes(nodes)
        
        print("\n" + "="*60)
        print("✅ 完成！")
        print("="*60)


if __name__ == "__main__":
    fetcher = N8nNodesFetcher()
    fetcher.run()

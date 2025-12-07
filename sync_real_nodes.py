"""
同步真实的 n8n 节点数据（596个节点）
从 Docker 容器中提取完整节点信息
"""

import json
import os
from datetime import datetime
from typing import Dict, List

class RealNodesSyncer:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        self.nodes_base_file = "n8n-all-nodes.json"
        self.nodes_langchain_file = "n8n-langchain-nodes.json"
        
    def load_real_nodes(self) -> Dict:
        """加载真实的节点数据"""
        print("📦 加载真实节点数据...")
        
        all_nodes = {}
        
        # 加载基础节点 (485个)
        if os.path.exists(self.nodes_base_file):
            with open(self.nodes_base_file, 'r', encoding='utf-8') as f:
                base_nodes = json.load(f)
                print(f"✅ 基础节点: {len(base_nodes)} 个")
                
                for node in base_nodes:
                    node_name = node.get('name', '')
                    if node_name:
                        all_nodes[node_name] = node
        
        # 加载 Langchain 节点 (111个)
        if os.path.exists(self.nodes_langchain_file):
            with open(self.nodes_langchain_file, 'r', encoding='utf-8') as f:
                langchain_nodes = json.load(f)
                print(f"✅ Langchain 节点: {len(langchain_nodes)} 个")
                
                for node in langchain_nodes:
                    node_name = node.get('name', '')
                    if node_name:
                        all_nodes[node_name] = node
        
        print(f"📊 总计: {len(all_nodes)} 个唯一节点")
        return all_nodes
    
    def categorize_nodes(self, nodes: Dict) -> Dict:
        """按类别分组节点"""
        print("\n🗂️  分类节点...")
        
        categories = {}
        
        for node_name, node_info in nodes.items():
            # 从节点信息中提取类别
            category = "Other"
            
            # 根据节点名称判断类别
            if "langchain" in node_name.lower():
                if "agent" in node_name.lower():
                    category = "AI - Agents"
                elif "chain" in node_name.lower():
                    category = "AI - Chains"
                elif "tool" in node_name.lower():
                    category = "AI - Tools"
                elif "vector" in node_name.lower():
                    category = "AI - Vector Stores"
                elif "memory" in node_name.lower():
                    category = "AI - Memory"
                elif "embedding" in node_name.lower():
                    category = "AI - Embeddings"
                elif "lm" in node_name.lower() or "model" in node_name.lower():
                    category = "AI - Models"
                else:
                    category = "AI - Other"
            elif any(x in node_name.lower() for x in ["openai", "anthropic", "cohere", "huggingface"]):
                category = "AI - Providers"
            elif any(x in node_name.lower() for x in ["trigger", "webhook", "schedule"]):
                category = "Triggers"
            elif any(x in node_name.lower() for x in ["http", "request", "api"]):
                category = "Core - HTTP"
            elif any(x in node_name.lower() for x in ["code", "function", "javascript"]):
                category = "Core - Code"
            elif any(x in node_name.lower() for x in ["if", "switch", "merge", "split"]):
                category = "Core - Flow Control"
            elif any(x in node_name.lower() for x in ["set", "edit", "move"]):
                category = "Core - Data"
            elif any(x in node_name.lower() for x in ["postgres", "mysql", "mongodb", "redis", "sql"]):
                category = "Database"
            elif any(x in node_name.lower() for x in ["gmail", "email", "slack", "telegram", "discord"]):
                category = "Communication"
            elif any(x in node_name.lower() for x in ["drive", "dropbox", "s3", "storage"]):
                category = "Storage"
            elif any(x in node_name.lower() for x in ["sheets", "excel", "airtable", "notion"]):
                category = "Productivity"
            elif any(x in node_name.lower() for x in ["salesforce", "hubspot", "crm"]):
                category = "CRM"
            elif any(x in node_name.lower() for x in ["github", "gitlab", "jira", "jenkins"]):
                category = "Development"
            elif any(x in node_name.lower() for x in ["file", "read", "write"]):
                category = "Files"
            
            if category not in categories:
                categories[category] = []
            
            categories[category].append(node_name)
        
        # 显示统计
        print("\n📊 节点分类统计:")
        for category in sorted(categories.keys()):
            print(f"   {category}: {len(categories[category])} 个")
        
        return categories
    
    def build_search_index(self, nodes: Dict) -> Dict:
        """构建搜索索引"""
        print("\n🔍 构建搜索索引...")
        
        search_index = {}
        
        for node_name, node_info in nodes.items():
            keywords = [
                node_name.lower(),
                node_info.get('displayName', '').lower(),
                node_info.get('description', '').lower(),
            ]
            
            # 添加标签
            if 'codex' in node_info:
                tags = node_info['codex'].get('tags', [])
                keywords.extend([tag.lower() for tag in tags])
            
            search_index[node_name] = {
                "keywords": [k for k in keywords if k],
                "displayName": node_info.get('displayName', node_name),
                "description": node_info.get('description', '')
            }
        
        print(f"✅ 索引已创建: {len(search_index)} 个节点")
        return search_index
    
    def save_complete_knowledge(self, nodes: Dict, categories: Dict, search_index: Dict):
        """保存完整知识库"""
        print("\n💾 保存知识库...")
        
        # 保存完整节点信息
        nodes_file = f"{self.base_dir}/official_nodes/all_nodes.json"
        os.makedirs(os.path.dirname(nodes_file), exist_ok=True)
        
        nodes_data = {
            "last_updated": datetime.now().isoformat(),
            "total_nodes": len(nodes),
            "source": "n8n Docker Container (Real Data)",
            "categories": categories,
            "nodes": nodes
        }
        
        with open(nodes_file, 'w', encoding='utf-8') as f:
            json.dump(nodes_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 节点数据已保存: {nodes_file}")
        
        # 保存搜索索引
        index_file = f"{self.base_dir}/knowledge_index.json"
        
        index_data = {
            "version": "2.0.0",
            "last_updated": datetime.now().isoformat(),
            "statistics": {
                "total_nodes": len(nodes),
                "total_categories": len(categories),
                "source": "Real n8n Data"
            },
            "categories": list(categories.keys()),
            "search_index": search_index,
            "quick_access": {
                "ai_nodes": [n for n in nodes.keys() if "langchain" in n.lower() or "openai" in n.lower()][:20],
                "popular_nodes": [
                    "n8n-nodes-base.httpRequest",
                    "n8n-nodes-base.webhook",
                    "n8n-nodes-base.code",
                    "n8n-nodes-base.set",
                    "@n8n/n8n-nodes-langchain.agent"
                ]
            }
        }
        
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(index_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 索引已保存: {index_file}")
    
    def run(self):
        """执行完整同步"""
        print("="*60)
        print("🚀 同步真实 n8n 节点数据 (596 个节点)")
        print("="*60 + "\n")
        
        # 加载节点
        nodes = self.load_real_nodes()
        
        if not nodes:
            print("❌ 未找到节点数据文件")
            print("请先运行以下命令从 Docker 提取节点:")
            print('docker cp "n8n-setup-n8n-1:/usr/local/lib/node_modules/n8n/node_modules/.pnpm/n8n-nodes-base@.../nodes.json" "./n8n-all-nodes.json"')
            return
        
        # 分类节点
        categories = self.categorize_nodes(nodes)
        
        # 构建搜索索引
        search_index = self.build_search_index(nodes)
        
        # 保存知识库
        self.save_complete_knowledge(nodes, categories, search_index)
        
        print("\n" + "="*60)
        print(f"✅ 同步完成！共 {len(nodes)} 个节点")
        print("="*60)


if __name__ == "__main__":
    syncer = RealNodesSyncer()
    syncer.run()

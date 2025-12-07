#!/usr/bin/env python3
"""
n8n 知识库构建器
自动抓取和更新 n8n 官方文档、节点说明、工作流模板
"""

import json
import os
import requests
from datetime import datetime
from pathlib import Path
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class N8NKnowledgeBaseBuilder:
    def __init__(self, base_dir='knowledge_base'):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(exist_ok=True)
        
        # 创建子目录
        self.dirs = {
            'nodes': self.base_dir / 'nodes',
            'workflows': self.base_dir / 'workflows',
            'docs': self.base_dir / 'docs',
            'community': self.base_dir / 'community',
            'templates': self.base_dir / 'templates'
        }
        
        for dir_path in self.dirs.values():
            dir_path.mkdir(exist_ok=True)
        
        self.metadata_file = self.base_dir / 'metadata.json'
        self.load_metadata()
    
    def load_metadata(self):
        """加载元数据"""
        if self.metadata_file.exists():
            with open(self.metadata_file, 'r', encoding='utf-8') as f:
                self.metadata = json.load(f)
        else:
            self.metadata = {
                'last_update': None,
                'version': '1.0',
                'nodes_count': 0,
                'workflows_count': 0,
                'docs_count': 0
            }
    
    def save_metadata(self):
        """保存元数据"""
        self.metadata['last_update'] = datetime.now().isoformat()
        with open(self.metadata_file, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f, indent=2, ensure_ascii=False)
    
    def fetch_n8n_nodes_list(self):
        """获取 n8n 节点列表"""
        logger.info("获取 n8n 节点列表...")
        
        # n8n 核心节点列表
        core_nodes = [
            'httpRequest', 'webhook', 'set', 'code', 'if', 'switch',
            'merge', 'split', 'wait', 'schedule', 'manual',
            'email', 'slack', 'telegram', 'discord',
            'mysql', 'postgres', 'mongodb', 'redis',
            'googleSheets', 'airtable', 'notion',
            'aws', 'googleCloud', 'azure',
            'github', 'gitlab', 'jira',
            'stripe', 'paypal', 'shopify'
        ]
        
        nodes_data = {}
        
        for node_name in core_nodes:
            try:
                node_info = self.fetch_node_documentation(node_name)
                if node_info:
                    nodes_data[node_name] = node_info
                    logger.info(f"✓ 获取节点: {node_name}")
                time.sleep(0.5)  # 避免请求过快
            except Exception as e:
                logger.error(f"✗ 获取节点失败 {node_name}: {e}")
        
        # 保存节点数据
        nodes_file = self.dirs['nodes'] / 'core_nodes.json'
        with open(nodes_file, 'w', encoding='utf-8') as f:
            json.dump(nodes_data, f, indent=2, ensure_ascii=False)
        
        self.metadata['nodes_count'] = len(nodes_data)
        logger.info(f"✓ 保存了 {len(nodes_data)} 个节点信息")
        
        return nodes_data
    
    def fetch_node_documentation(self, node_name):
        """获取单个节点的文档"""
        # 构建节点信息
        node_info = {
            'name': node_name,
            'displayName': self.format_display_name(node_name),
            'category': self.get_node_category(node_name),
            'description': '',
            'parameters': {},
            'examples': [],
            'use_cases': [],
            'best_practices': [],
            'common_next_nodes': [],
            'fetched_at': datetime.now().isoformat()
        }
        
        # 尝试从 n8n API 获取
        try:
            # 这里可以添加实际的 API 调用
            # response = requests.get(f'https://api.n8n.io/nodes/{node_name}')
            pass
        except:
            pass
        
        return node_info
    
    def fetch_workflow_templates(self):
        """获取工作流模板"""
        logger.info("获取工作流模板...")
        
        # 模拟获取模板（实际应该从 n8n.io 获取）
        templates = []
        
        template_categories = [
            'ai-workflows',
            'data-processing',
            'automation',
            'integrations',
            'notifications'
        ]
        
        for category in template_categories:
            try:
                category_templates = self.fetch_templates_by_category(category)
                templates.extend(category_templates)
                logger.info(f"✓ 获取分类: {category}")
                time.sleep(0.5)
            except Exception as e:
                logger.error(f"✗ 获取分类失败 {category}: {e}")
        
        # 保存模板
        templates_file = self.dirs['templates'] / 'workflow_templates.json'
        with open(templates_file, 'w', encoding='utf-8') as f:
            json.dump(templates, f, indent=2, ensure_ascii=False)
        
        self.metadata['workflows_count'] = len(templates)
        logger.info(f"✓ 保存了 {len(templates)} 个工作流模板")
        
        return templates
    
    def fetch_templates_by_category(self, category):
        """按分类获取模板"""
        # 这里应该实际调用 n8n API
        # 现在返回示例数据
        return []
    
    def fetch_community_nodes(self):
        """获取社区节点"""
        logger.info("获取社区节点...")
        
        community_nodes = []
        
        # 保存社区节点
        community_file = self.dirs['community'] / 'community_nodes.json'
        with open(community_file, 'w', encoding='utf-8') as f:
            json.dump(community_nodes, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✓ 保存了 {len(community_nodes)} 个社区节点")
        
        return community_nodes
    
    def build_search_index(self):
        """构建搜索索引"""
        logger.info("构建搜索索引...")
        
        search_index = {
            'nodes': {},
            'workflows': {},
            'keywords': {}
        }
        
        # 索引节点
        nodes_file = self.dirs['nodes'] / 'core_nodes.json'
        if nodes_file.exists():
            with open(nodes_file, 'r', encoding='utf-8') as f:
                nodes = json.load(f)
                
            for node_name, node_info in nodes.items():
                # 提取关键词
                keywords = self.extract_keywords(node_info)
                search_index['nodes'][node_name] = {
                    'name': node_name,
                    'displayName': node_info.get('displayName', ''),
                    'keywords': keywords,
                    'category': node_info.get('category', '')
                }
        
        # 保存索引
        index_file = self.base_dir / 'search_index.json'
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(search_index, f, indent=2, ensure_ascii=False)
        
        logger.info("✓ 搜索索引构建完成")
        
        return search_index
    
    def extract_keywords(self, node_info):
        """提取关键词"""
        keywords = []
        
        # 从名称提取
        if 'name' in node_info:
            keywords.append(node_info['name'].lower())
        
        # 从描述提取
        if 'description' in node_info:
            keywords.extend(node_info['description'].lower().split())
        
        # 从用例提取
        if 'use_cases' in node_info:
            for use_case in node_info['use_cases']:
                keywords.extend(use_case.lower().split())
        
        return list(set(keywords))
    
    def format_display_name(self, node_name):
        """格式化显示名称"""
        # 将驼峰命名转换为空格分隔
        import re
        return re.sub(r'([A-Z])', r' \1', node_name).strip()
    
    def get_node_category(self, node_name):
        """获取节点分类"""
        categories = {
            'httpRequest': 'Core Nodes',
            'webhook': 'Triggers',
            'set': 'Data Transformation',
            'code': 'Core Nodes',
            'if': 'Flow Control',
            'mysql': 'Database',
            'slack': 'Communication',
            'googleSheets': 'Productivity'
        }
        return categories.get(node_name, 'Other')
    
    def update_all(self):
        """更新所有知识库"""
        logger.info("=" * 60)
        logger.info("开始更新 n8n 知识库")
        logger.info("=" * 60)
        
        # 1. 获取节点列表
        nodes = self.fetch_n8n_nodes_list()
        
        # 2. 获取工作流模板
        templates = self.fetch_workflow_templates()
        
        # 3. 获取社区节点
        community = self.fetch_community_nodes()
        
        # 4. 构建搜索索引
        index = self.build_search_index()
        
        # 5. 保存元数据
        self.save_metadata()
        
        logger.info("=" * 60)
        logger.info("知识库更新完成！")
        logger.info(f"节点数量: {self.metadata['nodes_count']}")
        logger.info(f"工作流数量: {self.metadata['workflows_count']}")
        logger.info(f"更新时间: {self.metadata['last_update']}")
        logger.info("=" * 60)
        
        return {
            'nodes': nodes,
            'templates': templates,
            'community': community,
            'index': index
        }
    
    def search(self, query):
        """搜索知识库"""
        index_file = self.base_dir / 'search_index.json'
        if not index_file.exists():
            return []
        
        with open(index_file, 'r', encoding='utf-8') as f:
            index = json.load(f)
        
        results = []
        query_lower = query.lower()
        
        # 搜索节点
        for node_name, node_data in index['nodes'].items():
            score = 0
            
            # 名称匹配
            if query_lower in node_data['name'].lower():
                score += 10
            
            # 关键词匹配
            for keyword in node_data['keywords']:
                if query_lower in keyword:
                    score += 1
            
            if score > 0:
                results.append({
                    'type': 'node',
                    'name': node_name,
                    'displayName': node_data['displayName'],
                    'score': score
                })
        
        # 按分数排序
        results.sort(key=lambda x: x['score'], reverse=True)
        
        return results[:10]


def main():
    """主函数"""
    builder = N8NKnowledgeBaseBuilder()
    
    print("\n🧠 n8n 知识库构建器")
    print("=" * 60)
    print("1. 更新知识库")
    print("2. 搜索节点")
    print("3. 查看统计")
    print("4. 退出")
    print("=" * 60)
    
    while True:
        choice = input("\n请选择操作 (1-4): ").strip()
        
        if choice == '1':
            builder.update_all()
        
        elif choice == '2':
            query = input("输入搜索关键词: ").strip()
            results = builder.search(query)
            
            if results:
                print(f"\n找到 {len(results)} 个结果:")
                for i, result in enumerate(results, 1):
                    print(f"{i}. {result['displayName']} ({result['name']}) - 匹配度: {result['score']}")
            else:
                print("未找到匹配结果")
        
        elif choice == '3':
            print(f"\n知识库统计:")
            print(f"节点数量: {builder.metadata['nodes_count']}")
            print(f"工作流数量: {builder.metadata['workflows_count']}")
            print(f"最后更新: {builder.metadata['last_update']}")
        
        elif choice == '4':
            print("再见！")
            break
        
        else:
            print("无效选择，请重试")


if __name__ == '__main__':
    main()

"""
n8n 官方文档和社区爬虫
获取：社区节点、节点关系、工作流模式
"""

import requests
from bs4 import BeautifulSoup
import json
import os
import time
from typing import Dict, List, Set
from urllib.parse import urljoin, urlparse
import re

class N8nDocsScraper:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        self.docs_base = "https://docs.n8n.io"
        self.community_base = "https://community.n8n.io"
        self.npm_registry = "https://registry.npmjs.org"
        
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        self.visited_urls = set()
        self.node_relationships = {}
        self.workflow_patterns = []
        self.community_nodes = []
    
    def fetch_page(self, url: str, timeout: int = 10) -> str:
        """获取页面内容"""
        try:
            if url in self.visited_urls:
                return ""
            
            print(f"  获取: {url}")
            response = self.session.get(url, timeout=timeout)
            
            if response.status_code == 200:
                self.visited_urls.add(url)
                return response.text
            
        except Exception as e:
            print(f"  ❌ 错误: {e}")
        
        return ""
    
    def scrape_community_nodes_from_npm(self) -> List[Dict]:
        """从 NPM 搜索社区节点"""
        print("\n🔍 搜索 NPM 社区节点...")
        
        nodes = []
        page = 0
        max_pages = 10
        
        while page < max_pages:
            try:
                url = f"{self.npm_registry}/-/v1/search"
                params = {
                    "text": "n8n-nodes-",
                    "size": 250,
                    "from": page * 250
                }
                
                response = self.session.get(url, params=params, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    packages = data.get('objects', [])
                    
                    if not packages:
                        break
                    
                    for pkg in packages:
                        package_info = pkg.get('package', {})
                        node_name = package_info.get('name', '')
                        
                        # 只要 n8n-nodes- 开头的
                        if node_name.startswith('n8n-nodes-'):
                            nodes.append({
                                'name': node_name,
                                'version': package_info.get('version', ''),
                                'description': package_info.get('description', ''),
                                'author': package_info.get('author', {}).get('name', ''),
                                'keywords': package_info.get('keywords', []),
                                'npm_url': f"https://www.npmjs.com/package/{node_name}",
                                'downloads': pkg.get('score', {}).get('detail', {}).get('popularity', 0)
                            })
                    
                    print(f"  页 {page + 1}: 找到 {len(packages)} 个包")
                    page += 1
                    time.sleep(0.5)
                else:
                    break
                    
            except Exception as e:
                print(f"  ❌ NPM 搜索错误: {e}")
                break
        
        print(f"✅ 共找到 {len(nodes)} 个社区节点")
        return nodes

    
    def scrape_node_documentation(self) -> Dict:
        """爬取节点文档"""
        print("\n📚 爬取节点文档...")
        
        docs = {}
        
        # 核心节点文档
        core_nodes_url = f"{self.docs_base}/integrations/builtin/core-nodes/"
        
        html = self.fetch_page(core_nodes_url)
        if html:
            soup = BeautifulSoup(html, 'html.parser')
            
            # 查找所有节点链接
            links = soup.find_all('a', href=True)
            node_links = [
                urljoin(core_nodes_url, link['href'])
                for link in links
                if '/core-nodes/' in link['href']
            ]
            
            print(f"  找到 {len(node_links)} 个核心节点文档")
            
            for link in node_links[:50]:  # 限制数量
                node_doc = self.scrape_single_node_doc(link)
                if node_doc:
                    docs[node_doc['name']] = node_doc
                time.sleep(0.5)
        
        return docs
    
    def scrape_single_node_doc(self, url: str) -> Dict:
        """爬取单个节点文档"""
        html = self.fetch_page(url)
        if not html:
            return {}
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # 提取节点名称
        title = soup.find('h1')
        node_name = title.text.strip() if title else ""
        
        # 提取描述
        description = ""
        first_p = soup.find('p')
        if first_p:
            description = first_p.text.strip()
        
        # 提取使用示例
        examples = []
        code_blocks = soup.find_all('code')
        for code in code_blocks[:3]:
            examples.append(code.text.strip())
        
        # 提取相关节点
        related_nodes = []
        related_section = soup.find(string=re.compile(r'Related.*nodes', re.I))
        if related_section:
            parent = related_section.find_parent()
            if parent:
                links = parent.find_all('a')
                related_nodes = [link.text.strip() for link in links]
        
        return {
            'name': node_name,
            'url': url,
            'description': description,
            'examples': examples,
            'related_nodes': related_nodes
        }
    
    def scrape_workflow_templates(self) -> List[Dict]:
        """爬取工作流模板"""
        print("\n🔄 爬取工作流模板...")
        
        templates = []
        
        # n8n 官方模板页面
        templates_url = "https://n8n.io/workflows/"
        
        html = self.fetch_page(templates_url)
        if html:
            soup = BeautifulSoup(html, 'html.parser')
            
            # 查找模板卡片
            template_cards = soup.find_all('div', class_=re.compile(r'workflow|template', re.I))
            
            print(f"  找到 {len(template_cards)} 个模板")
            
            for card in template_cards[:20]:
                title_elem = card.find(['h2', 'h3', 'h4'])
                desc_elem = card.find('p')
                
                if title_elem:
                    templates.append({
                        'title': title_elem.text.strip(),
                        'description': desc_elem.text.strip() if desc_elem else '',
                        'source': 'official'
                    })
        
        return templates
    
    def analyze_node_relationships(self, workflows: List[Dict]) -> Dict:
        """分析节点之间的关系"""
        print("\n🔗 分析节点关系...")
        
        relationships = {}
        
        for workflow in workflows:
            nodes = workflow.get('nodes', [])
            
            # 分析相邻节点
            for i in range(len(nodes) - 1):
                current = nodes[i].get('type', '')
                next_node = nodes[i + 1].get('type', '')
                
                if current and next_node:
                    if current not in relationships:
                        relationships[current] = {
                            'often_followed_by': {},
                            'often_precedes': {},
                            'common_patterns': []
                        }
                    
                    # 记录后续节点
                    if next_node not in relationships[current]['often_followed_by']:
                        relationships[current]['often_followed_by'][next_node] = 0
                    relationships[current]['often_followed_by'][next_node] += 1
        
        return relationships
    
    def extract_workflow_patterns(self) -> List[Dict]:
        """提取常见工作流模式"""
        print("\n📋 提取工作流模式...")
        
        patterns = [
            {
                'name': 'Trigger → Process → Action',
                'description': '最基本的工作流模式',
                'nodes': ['Trigger', 'Data Processing', 'Action'],
                'example': 'Schedule Trigger → HTTP Request → Slack',
                'use_cases': ['定时任务', '数据同步', '通知发送']
            },
            {
                'name': 'Webhook → AI → Response',
                'description': 'AI 处理模式',
                'nodes': ['Webhook', 'AI Agent', 'Respond to Webhook'],
                'example': 'Webhook → OpenAI → Respond',
                'use_cases': ['AI 客服', '智能问答', '内容生成']
            },
            {
                'name': 'Trigger → Branch → Merge',
                'description': '条件分支模式',
                'nodes': ['Trigger', 'IF/Switch', 'Multiple Actions', 'Merge'],
                'example': 'Webhook → IF → [Action A, Action B] → Merge',
                'use_cases': ['条件处理', '多路分发', '复杂逻辑']
            },
            {
                'name': 'Data Source → Transform → Store',
                'description': 'ETL 模式',
                'nodes': ['Data Source', 'Code/Set', 'Database'],
                'example': 'HTTP Request → Code → PostgreSQL',
                'use_cases': ['数据采集', '数据清洗', '数据存储']
            },
            {
                'name': 'RAG Pattern',
                'description': 'AI 检索增强生成',
                'nodes': ['Trigger', 'Vector Store Retriever', 'AI Agent', 'Response'],
                'example': 'Chat Trigger → Vector Store → AI Agent → Respond',
                'use_cases': ['知识库问答', '文档检索', '智能助手']
            }
        ]
        
        return patterns
    
    def scrape_community_discussions(self) -> List[Dict]:
        """爬取社区讨论（获取节点使用经验）"""
        print("\n💬 爬取社区讨论...")
        
        discussions = []
        
        # 社区热门话题
        topics_url = f"{self.community_base}/top"
        
        html = self.fetch_page(topics_url)
        if html:
            soup = BeautifulSoup(html, 'html.parser')
            
            # 查找话题
            topics = soup.find_all('a', class_=re.compile(r'topic|title', re.I))
            
            print(f"  找到 {len(topics)} 个话题")
            
            for topic in topics[:10]:
                discussions.append({
                    'title': topic.text.strip(),
                    'url': urljoin(self.community_base, topic.get('href', ''))
                })
        
        return discussions

    
    def build_node_compatibility_matrix(self) -> Dict:
        """构建节点兼容性矩阵"""
        print("\n🔲 构建节点兼容性矩阵...")
        
        matrix = {
            'triggers': {
                'compatible_with': ['all'],
                'description': '触发器可以连接任何节点'
            },
            'ai_nodes': {
                'compatible_with': ['data_processing', 'output'],
                'common_inputs': ['text', 'json'],
                'common_outputs': ['text', 'json', 'structured_data']
            },
            'data_processing': {
                'compatible_with': ['all'],
                'description': '数据处理节点可以连接任何节点'
            },
            'databases': {
                'input_types': ['json', 'structured_data'],
                'output_types': ['json', 'array']
            },
            'http_nodes': {
                'input_types': ['any'],
                'output_types': ['json', 'binary', 'text']
            }
        }
        
        return matrix
    
    def save_all_data(self, community_nodes, node_docs, templates, patterns, relationships):
        """保存所有数据"""
        print("\n💾 保存数据...")
        
        # 保存社区节点
        community_file = f"{self.base_dir}/community_nodes/all_community_nodes.json"
        os.makedirs(os.path.dirname(community_file), exist_ok=True)
        
        with open(community_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': time.strftime('%Y-%m-%d %H:%M:%S'),
                'total_nodes': len(community_nodes),
                'nodes': community_nodes
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 社区节点已保存: {len(community_nodes)} 个")
        
        # 保存节点文档
        docs_file = f"{self.base_dir}/node_documentation/all_docs.json"
        os.makedirs(os.path.dirname(docs_file), exist_ok=True)
        
        with open(docs_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': time.strftime('%Y-%m-%d %H:%M:%S'),
                'total_docs': len(node_docs),
                'docs': node_docs
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 节点文档已保存: {len(node_docs)} 个")
        
        # 保存工作流模板
        templates_file = f"{self.base_dir}/workflow_templates/official_templates.json"
        os.makedirs(os.path.dirname(templates_file), exist_ok=True)
        
        with open(templates_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': time.strftime('%Y-%m-%d %H:%M:%S'),
                'total_templates': len(templates),
                'templates': templates
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 工作流模板已保存: {len(templates)} 个")
        
        # 保存工作流模式
        patterns_file = f"{self.base_dir}/workflow_patterns/common_patterns.json"
        os.makedirs(os.path.dirname(patterns_file), exist_ok=True)
        
        with open(patterns_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': time.strftime('%Y-%m-%d %H:%M:%S'),
                'total_patterns': len(patterns),
                'patterns': patterns
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 工作流模式已保存: {len(patterns)} 个")
        
        # 保存节点关系
        relationships_file = f"{self.base_dir}/node_relationships/relationships.json"
        os.makedirs(os.path.dirname(relationships_file), exist_ok=True)
        
        with open(relationships_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': time.strftime('%Y-%m-%d %H:%M:%S'),
                'total_nodes': len(relationships),
                'relationships': relationships
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 节点关系已保存: {len(relationships)} 个节点")
        
        # 保存兼容性矩阵
        matrix = self.build_node_compatibility_matrix()
        matrix_file = f"{self.base_dir}/node_relationships/compatibility_matrix.json"
        
        with open(matrix_file, 'w', encoding='utf-8') as f:
            json.dump(matrix, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 兼容性矩阵已保存")
    
    def run(self):
        """执行完整爬取流程"""
        print("="*60)
        print("🚀 n8n 文档和社区爬虫")
        print("="*60)
        print("\n目标:")
        print("  1. 社区节点列表")
        print("  2. 节点文档")
        print("  3. 工作流模板")
        print("  4. 节点关系")
        print("  5. 工作流模式")
        print("\n" + "="*60 + "\n")
        
        start_time = time.time()
        
        # 1. 爬取社区节点
        community_nodes = self.scrape_community_nodes_from_npm()
        
        # 2. 爬取节点文档
        node_docs = self.scrape_node_documentation()
        
        # 3. 爬取工作流模板
        templates = self.scrape_workflow_templates()
        
        # 4. 提取工作流模式
        patterns = self.extract_workflow_patterns()
        
        # 5. 分析节点关系（基于模板）
        relationships = self.analyze_node_relationships(templates)
        
        # 6. 保存所有数据
        self.save_all_data(community_nodes, node_docs, templates, patterns, relationships)
        
        elapsed = time.time() - start_time
        
        print("\n" + "="*60)
        print("✅ 爬取完成！")
        print("="*60)
        print(f"📊 统计:")
        print(f"  - 社区节点: {len(community_nodes)}")
        print(f"  - 节点文档: {len(node_docs)}")
        print(f"  - 工作流模板: {len(templates)}")
        print(f"  - 工作流模式: {len(patterns)}")
        print(f"  - 节点关系: {len(relationships)}")
        print(f"⏱️  耗时: {elapsed:.1f} 秒")
        print("="*60 + "\n")


if __name__ == "__main__":
    scraper = N8nDocsScraper()
    scraper.run()

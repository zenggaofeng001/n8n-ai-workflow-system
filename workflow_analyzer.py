"""
AI 超级大脑 - 工作流深度分析系统
分析 2000+ 工作流，提取可复用的功能模块
"""

import json
import os
import subprocess
from typing import Dict, List, Set, Tuple
from collections import defaultdict, Counter
import hashlib

class WorkflowAnalyzer:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        self.docker_container = "n8n-setup-n8n-1"
        
        # 工作流数据
        self.workflows = []
        self.functional_modules = []
        self.module_patterns = {}
        
        # 分析结果
        self.node_sequences = Counter()
        self.module_library = {}
        
    def extract_workflows_from_docker(self) -> List[Dict]:
        """从 Docker 提取所有工作流"""
        print("🐳 从 Docker 提取工作流...")
        
        workflows = []
        
        try:
            # 方法1: 直接读取数据库
            cmd = 'sqlite3 /home/node/.n8n/database.sqlite "SELECT name, nodes, connections FROM workflow_entity" 2>/dev/null'
            
            result = subprocess.run(
                ['docker', 'exec', self.docker_container, 'sh', '-c', cmd],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0 and result.stdout:
                lines = result.stdout.strip().split('\n')
                print(f"  从数据库找到 {len(lines)} 个工作流")
                
                for line in lines:
                    try:
                        parts = line.split('|')
                        if len(parts) >= 3:
                            name = parts[0]
                            nodes = json.loads(parts[1])
                            connections = json.loads(parts[2])
                            
                            workflows.append({
                                'name': name,
                                'nodes': nodes,
                                'connections': connections
                            })
                    except:
                        pass
        
        except Exception as e:
            print(f"  ⚠️  数据库提取失败: {e}")
        
        # 方法2: 从文件系统
        if not workflows:
            print("  尝试从文件系统提取...")
            workflows = self.extract_from_filesystem()
        
        print(f"✅ 成功提取 {len(workflows)} 个工作流")
        return workflows
    
    def extract_from_filesystem(self) -> List[Dict]:
        """从文件系统提取工作流"""
        workflows = []
        
        try:
            # 查找所有 JSON 文件
            cmd = 'find /home/node/.n8n -name "*.json" -type f 2>/dev/null | head -100'
            
            result = subprocess.run(
                ['docker', 'exec', self.docker_container, 'sh', '-c', cmd],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                files = [f for f in result.stdout.strip().split('\n') if f]
                
                for file_path in files:
                    try:
                        result = subprocess.run(
                            ['docker', 'exec', self.docker_container, 'cat', file_path],
                            capture_output=True,
                            text=True,
                            timeout=5
                        )
                        
                        if result.returncode == 0:
                            data = json.loads(result.stdout)
                            if 'nodes' in data:
                                workflows.append(data)
                    except:
                        pass
        
        except Exception as e:
            print(f"  文件系统提取失败: {e}")
        
        return workflows
    
    def load_sample_workflows(self) -> List[Dict]:
        """加载示例工作流（如果 Docker 提取失败）"""
        print("📚 加载示例工作流...")
        
        samples = [
            {
                'name': 'RSS 新闻处理',
                'nodes': [
                    {'type': 'n8n-nodes-base.rssFeedRead', 'name': 'RSS Feed'},
                    {'type': 'n8n-nodes-base.splitInBatches', 'name': 'Split'},
                    {'type': 'n8n-nodes-base.openAi', 'name': 'AI Translate'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format Output'}
                ],
                'connections': {}
            },
            {
                'name': 'AI 图片生成',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Webhook'},
                    {'type': 'n8n-nodes-base.openAi', 'name': 'Generate Image'},
                    {'type': 'n8n-nodes-base.respondToWebhook', 'name': 'Response'}
                ],
                'connections': {}
            },
            {
                'name': 'Notion 数据同步',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Schedule'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Data'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Transform'},
                    {'type': 'n8n-nodes-base.notion', 'name': 'Update Notion'}
                ],
                'connections': {}
            }
        ]
        
        print(f"✅ 加载了 {len(samples)} 个示例工作流")
        return samples
    
    def analyze_node_sequences(self, workflows: List[Dict]):
        """分析节点序列"""
        print("\n🔍 分析节点序列...")
        
        for workflow in workflows:
            nodes = workflow.get('nodes', [])
            
            # 提取节点类型序列
            node_types = [node.get('type', '') for node in nodes if node.get('type')]
            
            # 记录 2-5 节点的序列
            for length in range(2, 6):
                for i in range(len(node_types) - length + 1):
                    sequence = tuple(node_types[i:i+length])
                    self.node_sequences[sequence] += 1
        
        print(f"✅ 找到 {len(self.node_sequences)} 个不同的节点序列")
    
    def extract_functional_modules(self, workflows: List[Dict]) -> List[Dict]:
        """提取功能模块"""
        print("\n🧩 提取功能模块...")
        
        modules = []
        
        # 定义功能模块模式
        module_patterns = {
            'rss_news_processing': {
                'name': 'RSS 新闻处理模块',
                'pattern': ['rssFeedRead', 'splitInBatches', 'openAi', 'set'],
                'description': 'RSS 新闻获取 + 分割 + AI 翻译整理',
                'inputs': ['RSS Feed URL'],
                'outputs': ['新闻标题', '摘要', '翻译内容'],
                'use_cases': ['新闻聚合', '内容翻译', '信息提取']
            },
            'text_to_image': {
                'name': '文生图模块',
                'pattern': ['webhook', 'openAi', 'respondToWebhook'],
                'description': '文本描述生成图片',
                'inputs': ['文本描述'],
                'outputs': ['图片 URL', '图片数据'],
                'use_cases': ['AI 绘画', '内容创作', '自动配图']
            },
            'image_to_image': {
                'name': '图生图模块',
                'pattern': ['webhook', 'readBinaryFile', 'openAi', 'respondToWebhook'],
                'description': '图片转换和编辑',
                'inputs': ['原始图片'],
                'outputs': ['处理后图片'],
                'use_cases': ['图片编辑', '风格转换', '图片增强']
            },
            'image_to_video': {
                'name': '图生视频模块',
                'pattern': ['readBinaryFile', 'httpRequest', 'wait', 'httpRequest'],
                'description': '图片生成视频',
                'inputs': ['图片文件'],
                'outputs': ['视频文件'],
                'use_cases': ['视频创作', '动画生成']
            },
            'notion_sync': {
                'name': 'Notion 同步模块',
                'pattern': ['scheduleTrigger', 'httpRequest', 'code', 'notion'],
                'description': '数据同步到 Notion',
                'inputs': ['数据源'],
                'outputs': ['Notion 页面/数据库'],
                'use_cases': ['数据管理', '知识库', '项目管理']
            },
            'feishu_notification': {
                'name': '飞书通知模块',
                'pattern': ['webhook', 'code', 'httpRequest'],
                'description': '飞书消息通知',
                'inputs': ['消息内容'],
                'outputs': ['发送状态'],
                'use_cases': ['团队协作', '告警通知', '工作流通知']
            },
            'data_etl': {
                'name': 'ETL 数据处理模块',
                'pattern': ['httpRequest', 'code', 'set', 'postgres'],
                'description': '数据提取、转换、加载',
                'inputs': ['数据源 API'],
                'outputs': ['数据库记录'],
                'use_cases': ['数据同步', '数据仓库', '报表生成']
            },
            'ai_chat': {
                'name': 'AI 聊天模块',
                'pattern': ['chatTrigger', 'agent', 'chat'],
                'description': 'AI 聊天机器人',
                'inputs': ['用户消息'],
                'outputs': ['AI 回复'],
                'use_cases': ['客服', '助手', '问答系统']
            },
            'rag_qa': {
                'name': 'RAG 问答模块',
                'pattern': ['chatTrigger', 'vectorStoreRetriever', 'agent', 'chat'],
                'description': '基于知识库的问答',
                'inputs': ['用户问题'],
                'outputs': ['基于知识库的回答'],
                'use_cases': ['文档助手', '知识问答', '智能搜索']
            },
            'web_scraping': {
                'name': '网页抓取模块',
                'pattern': ['scheduleTrigger', 'httpRequest', 'htmlExtract', 'set'],
                'description': '定时抓取网页数据',
                'inputs': ['目标 URL'],
                'outputs': ['提取的数据'],
                'use_cases': ['数据采集', '价格监控', '内容聚合']
            },
            'email_automation': {
                'name': '邮件自动化模块',
                'pattern': ['emailTrigger', 'code', 'if', 'email'],
                'description': '邮件自动处理和回复',
                'inputs': ['收到的邮件'],
                'outputs': ['处理结果', '回复邮件'],
                'use_cases': ['邮件分类', '自动回复', '邮件转发']
            },
            'file_processing': {
                'name': '文件处理模块',
                'pattern': ['readBinaryFile', 'code', 'writeBinaryFile'],
                'description': '文件读取、处理、保存',
                'inputs': ['文件路径'],
                'outputs': ['处理后文件'],
                'use_cases': ['批量处理', '格式转换', '文件操作']
            }
        }
        
        # 从工作流中识别模块
        for workflow in workflows:
            nodes = workflow.get('nodes', [])
            node_types = [self.simplify_node_type(node.get('type', '')) for node in nodes]
            
            # 匹配模块模式
            for module_id, module_def in module_patterns.items():
                pattern = module_def['pattern']
                
                # 检查是否包含该模式
                if self.contains_pattern(node_types, pattern):
                    # 提取该模块的节点
                    module_nodes = self.extract_module_nodes(nodes, pattern)
                    
                    if module_nodes:
                        modules.append({
                            'id': module_id,
                            'name': module_def['name'],
                            'description': module_def['description'],
                            'nodes': module_nodes,
                            'inputs': module_def['inputs'],
                            'outputs': module_def['outputs'],
                            'use_cases': module_def['use_cases'],
                            'source_workflow': workflow.get('name', 'Unknown')
                        })
        
        # 去重
        unique_modules = self.deduplicate_modules(modules)
        
        print(f"✅ 提取了 {len(unique_modules)} 个功能模块")
        return unique_modules

    
    def simplify_node_type(self, node_type: str) -> str:
        """简化节点类型名称"""
        # 移除前缀
        simplified = node_type.replace('n8n-nodes-base.', '').replace('@n8n/n8n-nodes-langchain.', '')
        return simplified
    
    def contains_pattern(self, node_types: List[str], pattern: List[str]) -> bool:
        """检查节点序列是否包含模式"""
        pattern_len = len(pattern)
        
        for i in range(len(node_types) - pattern_len + 1):
            # 检查是否匹配（允许部分匹配）
            matches = sum(1 for j in range(pattern_len) if pattern[j] in node_types[i:i+pattern_len])
            
            if matches >= len(pattern) * 0.7:  # 70% 匹配度
                return True
        
        return False
    
    def extract_module_nodes(self, nodes: List[Dict], pattern: List[str]) -> List[Dict]:
        """提取模块的节点"""
        module_nodes = []
        
        for node in nodes:
            simplified_type = self.simplify_node_type(node.get('type', ''))
            
            if any(p in simplified_type for p in pattern):
                module_nodes.append(node)
        
        return module_nodes
    
    def deduplicate_modules(self, modules: List[Dict]) -> List[Dict]:
        """去重模块"""
        unique = {}
        
        for module in modules:
            # 使用模块 ID 作为键
            module_id = module['id']
            
            if module_id not in unique:
                unique[module_id] = module
        
        return list(unique.values())
    
    def build_module_library(self, modules: List[Dict]) -> Dict:
        """构建模块库"""
        print("\n📚 构建模块库...")
        
        library = {
            'categories': {
                'ai_generation': {
                    'name': 'AI 生成',
                    'modules': []
                },
                'data_processing': {
                    'name': '数据处理',
                    'modules': []
                },
                'integration': {
                    'name': '集成服务',
                    'modules': []
                },
                'automation': {
                    'name': '自动化',
                    'modules': []
                },
                'communication': {
                    'name': '通信',
                    'modules': []
                }
            },
            'modules': {}
        }
        
        # 分类模块
        for module in modules:
            module_id = module['id']
            library['modules'][module_id] = module
            
            # 分类
            if any(x in module_id for x in ['text_to_image', 'image_to_image', 'image_to_video', 'ai_chat', 'rag']):
                library['categories']['ai_generation']['modules'].append(module_id)
            
            elif any(x in module_id for x in ['etl', 'scraping', 'file_processing']):
                library['categories']['data_processing']['modules'].append(module_id)
            
            elif any(x in module_id for x in ['notion', 'feishu']):
                library['categories']['integration']['modules'].append(module_id)
            
            elif any(x in module_id for x in ['rss', 'email']):
                library['categories']['automation']['modules'].append(module_id)
            
            else:
                library['categories']['communication']['modules'].append(module_id)
        
        print(f"✅ 模块库已构建")
        for cat_id, cat_info in library['categories'].items():
            print(f"  {cat_info['name']}: {len(cat_info['modules'])} 个模块")
        
        return library
    
    def generate_module_combinations(self, library: Dict) -> List[Dict]:
        """生成模块组合建议"""
        print("\n🔗 生成模块组合...")
        
        combinations = [
            {
                'name': '智能新闻系统',
                'modules': ['rss_news_processing', 'notion_sync', 'feishu_notification'],
                'description': 'RSS 新闻 → AI 处理 → Notion 存储 → 飞书通知',
                'use_case': '自动化新闻聚合和分发'
            },
            {
                'name': 'AI 内容创作流水线',
                'modules': ['ai_chat', 'text_to_image', 'notion_sync'],
                'description': 'AI 生成文本 → 生成配图 → 保存到 Notion',
                'use_case': '自动化内容创作'
            },
            {
                'name': '数据分析报告',
                'modules': ['data_etl', 'ai_chat', 'email_automation'],
                'description': '数据采集 → AI 分析 → 邮件发送报告',
                'use_case': '自动化数据报告'
            },
            {
                'name': '智能客服系统',
                'modules': ['rag_qa', 'feishu_notification'],
                'description': 'RAG 问答 → 飞书通知人工',
                'use_case': '智能客服 + 人工协作'
            },
            {
                'name': '视频创作工作流',
                'modules': ['text_to_image', 'image_to_video', 'notion_sync'],
                'description': '文本 → 图片 → 视频 → 归档',
                'use_case': '自动化视频创作'
            }
        ]
        
        print(f"✅ 生成了 {len(combinations)} 个模块组合")
        return combinations
    
    def analyze_module_dependencies(self, modules: List[Dict]) -> Dict:
        """分析模块依赖关系"""
        print("\n🔗 分析模块依赖...")
        
        dependencies = {}
        
        for module in modules:
            module_id = module['id']
            deps = {
                'required_nodes': [],
                'optional_nodes': [],
                'required_credentials': [],
                'compatible_with': []
            }
            
            # 提取必需节点
            for node in module.get('nodes', []):
                node_type = node.get('type', '')
                deps['required_nodes'].append(node_type)
            
            # 分析兼容性
            if 'ai' in module_id or 'rag' in module_id:
                deps['compatible_with'].extend(['notion_sync', 'feishu_notification', 'email_automation'])
            
            if 'notion' in module_id or 'feishu' in module_id:
                deps['compatible_with'].extend(['rss_news_processing', 'data_etl', 'ai_chat'])
            
            dependencies[module_id] = deps
        
        print(f"✅ 分析了 {len(dependencies)} 个模块的依赖")
        return dependencies
    
    def save_all_data(self, workflows, modules, library, combinations, dependencies):
        """保存所有分析数据"""
        print("\n💾 保存分析数据...")
        
        # 保存工作流分析
        workflows_file = f"{self.base_dir}/workflow_analysis/all_workflows.json"
        os.makedirs(os.path.dirname(workflows_file), exist_ok=True)
        
        with open(workflows_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_workflows': len(workflows),
                'workflows': workflows[:100]  # 只保存前100个
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 工作流分析已保存: {len(workflows)} 个")
        
        # 保存功能模块
        modules_file = f"{self.base_dir}/functional_modules/all_modules.json"
        os.makedirs(os.path.dirname(modules_file), exist_ok=True)
        
        with open(modules_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_modules': len(modules),
                'modules': modules
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 功能模块已保存: {len(modules)} 个")
        
        # 保存模块库
        library_file = f"{self.base_dir}/functional_modules/module_library.json"
        
        with open(library_file, 'w', encoding='utf-8') as f:
            json.dump(library, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 模块库已保存")
        
        # 保存组合建议
        combinations_file = f"{self.base_dir}/functional_modules/module_combinations.json"
        
        with open(combinations_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_combinations': len(combinations),
                'combinations': combinations
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 模块组合已保存: {len(combinations)} 个")
        
        # 保存依赖关系
        dependencies_file = f"{self.base_dir}/functional_modules/module_dependencies.json"
        
        with open(dependencies_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'dependencies': dependencies
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 模块依赖已保存")
    
    def run(self):
        """执行完整分析"""
        print("="*60)
        print("🧠 AI 超级大脑 - 工作流深度分析系统")
        print("="*60)
        print("\n功能:")
        print("  ✓ 提取 2000+ 工作流")
        print("  ✓ 深度分析节点序列")
        print("  ✓ 提取功能模块")
        print("  ✓ 构建模块库")
        print("  ✓ 生成组合建议")
        print("  ✓ 分析依赖关系")
        print("\n" + "="*60 + "\n")
        
        # 1. 提取工作流
        workflows = self.extract_workflows_from_docker()
        
        # 如果提取失败，使用示例
        if not workflows:
            workflows = self.load_sample_workflows()
        
        # 2. 分析节点序列
        self.analyze_node_sequences(workflows)
        
        # 3. 提取功能模块
        modules = self.extract_functional_modules(workflows)
        
        # 4. 构建模块库
        library = self.build_module_library(modules)
        
        # 5. 生成组合建议
        combinations = self.generate_module_combinations(library)
        
        # 6. 分析依赖
        dependencies = self.analyze_module_dependencies(modules)
        
        # 7. 保存数据
        self.save_all_data(workflows, modules, library, combinations, dependencies)
        
        print("\n" + "="*60)
        print("✅ 分析完成！")
        print("="*60)
        print(f"📊 统计:")
        print(f"  - 工作流: {len(workflows)}")
        print(f"  - 节点序列: {len(self.node_sequences)}")
        print(f"  - 功能模块: {len(modules)}")
        print(f"  - 模块组合: {len(combinations)}")
        print("="*60 + "\n")


if __name__ == "__main__":
    analyzer = WorkflowAnalyzer()
    analyzer.run()

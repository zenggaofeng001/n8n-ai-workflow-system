"""
构建节点知识图谱
基于节点类型、功能、常见模式构建关系
"""

import json
import os
from typing import Dict, List

class NodeKnowledgeGraph:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        
        # 加载数据
        self.nodes = self.load_nodes()
        self.community_nodes = self.load_community_nodes()
        
        # 知识图谱
        self.graph = {
            'nodes': {},
            'relationships': {},
            'patterns': [],
            'best_practices': []
        }
    
    def load_nodes(self) -> Dict:
        """加载官方节点"""
        file_path = f"{self.base_dir}/official_nodes/nodes_complete.json"
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('nodes', {})
        return {}
    
    def load_community_nodes(self) -> List:
        """加载社区节点"""
        file_path = f"{self.base_dir}/community_nodes/all_community_nodes.json"
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('nodes', [])
        return []
    
    def build_workflow_patterns(self) -> List[Dict]:
        """构建工作流模式"""
        print("📋 构建工作流模式...")
        
        patterns = [
            {
                'id': 'basic_automation',
                'name': '基础自动化',
                'pattern': ['Trigger', 'Action'],
                'examples': [
                    {
                        'nodes': ['Schedule Trigger', 'HTTP Request'],
                        'description': '定时调用 API',
                        'use_case': '定期数据同步'
                    },
                    {
                        'nodes': ['Webhook', 'Slack'],
                        'description': 'Webhook 通知',
                        'use_case': '实时通知'
                    }
                ]
            },
            {
                'id': 'data_processing',
                'name': '数据处理流程',
                'pattern': ['Source', 'Transform', 'Destination'],
                'examples': [
                    {
                        'nodes': ['HTTP Request', 'Code', 'PostgreSQL'],
                        'description': 'API 数据入库',
                        'use_case': 'ETL 流程'
                    },
                    {
                        'nodes': ['Google Sheets', 'Set', 'Airtable'],
                        'description': '数据迁移',
                        'use_case': '数据同步'
                    }
                ]
            },
            {
                'id': 'ai_workflow',
                'name': 'AI 工作流',
                'pattern': ['Trigger', 'AI Processing', 'Output'],
                'examples': [
                    {
                        'nodes': ['Webhook', 'OpenAI', 'Respond to Webhook'],
                        'description': 'AI API 服务',
                        'use_case': 'AI 接口'
                    },
                    {
                        'nodes': ['Chat Trigger', 'AI Agent', 'Chat'],
                        'description': 'AI 聊天机器人',
                        'use_case': '智能客服'
                    }
                ]
            },
            {
                'id': 'rag_pattern',
                'name': 'RAG 检索增强',
                'pattern': ['Trigger', 'Retrieval', 'Generation', 'Response'],
                'examples': [
                    {
                        'nodes': ['Chat Trigger', 'Vector Store Retriever', 'AI Agent', 'Chat'],
                        'description': '知识库问答',
                        'use_case': '文档助手'
                    }
                ]
            },
            {
                'id': 'conditional_flow',
                'name': '条件分支',
                'pattern': ['Trigger', 'Condition', 'Branch A', 'Branch B'],
                'examples': [
                    {
                        'nodes': ['Webhook', 'IF', 'Slack', 'Email'],
                        'description': '条件通知',
                        'use_case': '智能路由'
                    },
                    {
                        'nodes': ['Schedule', 'HTTP Request', 'Switch', 'Multiple Actions'],
                        'description': '多路分发',
                        'use_case': '复杂逻辑'
                    }
                ]
            },
            {
                'id': 'error_handling',
                'name': '错误处理',
                'pattern': ['Main Flow', 'Error Trigger', 'Error Handler'],
                'examples': [
                    {
                        'nodes': ['Any Node', 'Error Trigger', 'Slack'],
                        'description': '错误通知',
                        'use_case': '监控告警'
                    }
                ]
            },
            {
                'id': 'batch_processing',
                'name': '批量处理',
                'pattern': ['Source', 'Split In Batches', 'Process', 'Aggregate'],
                'examples': [
                    {
                        'nodes': ['HTTP Request', 'Split In Batches', 'Code', 'Merge'],
                        'description': '大数据处理',
                        'use_case': '批量操作'
                    }
                ]
            },
            {
                'id': 'multi_agent',
                'name': '多 Agent 协作',
                'pattern': ['Trigger', 'Agent 1', 'Agent 2', 'Agent 3', 'Output'],
                'examples': [
                    {
                        'nodes': ['Manual Trigger', 'Research Agent', 'Analysis Agent', 'Summary Agent', 'Set'],
                        'description': '多 Agent 研究',
                        'use_case': '复杂任务分解'
                    }
                ]
            }
        ]
        
        print(f"✅ 构建了 {len(patterns)} 个工作流模式")
        return patterns
    
    def build_node_relationships(self) -> Dict:
        """构建节点关系"""
        print("\n🔗 构建节点关系...")
        
        relationships = {}
        
        # 定义常见的节点关系
        common_flows = {
            # 触发器后面常跟的节点
            'scheduleTrigger': {
                'often_followed_by': ['httpRequest', 'code', 'postgres', 'mysql'],
                'description': '定时触发后通常进行数据获取或处理'
            },
            'webhook': {
                'often_followed_by': ['code', 'set', 'if', 'respondToWebhook'],
                'description': 'Webhook 后通常进行数据处理和响应'
            },
            'manualTrigger': {
                'often_followed_by': ['httpRequest', 'code', 'set'],
                'description': '手动触发用于测试和一次性任务'
            },
            
            # HTTP 节点
            'httpRequest': {
                'often_followed_by': ['code', 'set', 'if', 'postgres', 'slack'],
                'often_preceded_by': ['scheduleTrigger', 'webhook', 'manualTrigger'],
                'description': 'HTTP 请求后通常处理响应数据'
            },
            
            # 数据处理节点
            'code': {
                'often_followed_by': ['if', 'set', 'postgres', 'httpRequest'],
                'often_preceded_by': ['httpRequest', 'webhook', 'postgres'],
                'description': '代码节点用于复杂数据转换'
            },
            'set': {
                'often_followed_by': ['if', 'httpRequest', 'postgres', 'slack'],
                'often_preceded_by': ['httpRequest', 'code', 'webhook'],
                'description': 'Set 节点用于数据格式化'
            },
            'if': {
                'often_followed_by': ['slack', 'email', 'httpRequest', 'set'],
                'often_preceded_by': ['code', 'set', 'httpRequest'],
                'description': 'IF 节点用于条件分支'
            },
            
            # AI 节点
            'openAi': {
                'often_followed_by': ['set', 'respondToWebhook', 'slack', 'postgres'],
                'often_preceded_by': ['webhook', 'code', 'set'],
                'description': 'OpenAI 节点用于 AI 处理'
            },
            'agent': {
                'often_followed_by': ['chat', 'respondToWebhook', 'set'],
                'often_preceded_by': ['chatTrigger', 'webhook'],
                'description': 'AI Agent 用于智能任务'
            },
            
            # 数据库节点
            'postgres': {
                'often_followed_by': ['code', 'set', 'slack'],
                'often_preceded_by': ['code', 'set', 'httpRequest'],
                'description': 'PostgreSQL 用于数据存储和查询'
            },
            'mysql': {
                'often_followed_by': ['code', 'set', 'slack'],
                'often_preceded_by': ['code', 'set', 'httpRequest'],
                'description': 'MySQL 用于数据存储和查询'
            },
            
            # 通信节点
            'slack': {
                'often_preceded_by': ['if', 'code', 'set', 'httpRequest'],
                'description': 'Slack 通常作为通知输出'
            },
            'email': {
                'often_preceded_by': ['if', 'code', 'set'],
                'description': 'Email 通常作为通知输出'
            },
            
            # 响应节点
            'respondToWebhook': {
                'often_preceded_by': ['code', 'set', 'openAi', 'agent'],
                'description': 'Webhook 响应节点'
            }
        }
        
        relationships.update(common_flows)
        
        print(f"✅ 构建了 {len(relationships)} 个节点的关系")
        return relationships
    
    def build_best_practices(self) -> List[Dict]:
        """构建最佳实践"""
        print("\n💡 构建最佳实践...")
        
        practices = [
            {
                'category': 'workflow_design',
                'title': '使用错误处理',
                'description': '为关键节点添加 Error Trigger',
                'example': {
                    'nodes': ['Main Workflow', 'Error Trigger', 'Slack Notification'],
                    'benefit': '及时发现和处理错误'
                }
            },
            {
                'category': 'workflow_design',
                'title': '模块化设计',
                'description': '将复杂工作流拆分为子工作流',
                'example': {
                    'nodes': ['Main Workflow', 'Execute Workflow', 'Sub Workflow'],
                    'benefit': '提高可维护性和复用性'
                }
            },
            {
                'category': 'performance',
                'title': '批量处理',
                'description': '使用 Split In Batches 处理大量数据',
                'example': {
                    'nodes': ['Data Source', 'Split In Batches', 'Process', 'Merge'],
                    'benefit': '避免内存溢出，提高性能'
                }
            },
            {
                'category': 'ai_usage',
                'title': 'RAG 模式',
                'description': '使用向量存储增强 AI 回答',
                'example': {
                    'nodes': ['Chat Trigger', 'Vector Store', 'AI Agent', 'Response'],
                    'benefit': '提供准确的上下文信息'
                }
            },
            {
                'category': 'data_processing',
                'title': '数据验证',
                'description': '在处理前验证数据格式',
                'example': {
                    'nodes': ['Webhook', 'IF (validate)', 'Process', 'Error Response'],
                    'benefit': '避免无效数据导致错误'
                }
            },
            {
                'category': 'security',
                'title': '使用凭证',
                'description': '不要硬编码 API 密钥',
                'example': {
                    'nodes': ['HTTP Request with Credentials'],
                    'benefit': '保护敏感信息'
                }
            }
        ]
        
        print(f"✅ 构建了 {len(practices)} 条最佳实践")
        return practices
    
    def build_node_compatibility(self) -> Dict:
        """构建节点兼容性"""
        print("\n🔲 构建节点兼容性...")
        
        compatibility = {
            'input_output_types': {
                'triggers': {
                    'inputs': [],
                    'outputs': ['any']
                },
                'data_processing': {
                    'inputs': ['any'],
                    'outputs': ['any']
                },
                'ai_nodes': {
                    'inputs': ['text', 'json'],
                    'outputs': ['text', 'json', 'structured']
                },
                'databases': {
                    'inputs': ['json', 'structured'],
                    'outputs': ['json', 'array']
                },
                'http': {
                    'inputs': ['any'],
                    'outputs': ['json', 'binary', 'text']
                },
                'communication': {
                    'inputs': ['text', 'json'],
                    'outputs': ['status', 'json']
                }
            },
            'connection_rules': {
                'triggers_must_be_first': True,
                'respond_nodes_must_be_last': True,
                'error_trigger_is_special': True
            }
        }
        
        print(f"✅ 兼容性规则已构建")
        return compatibility
    
    def save_knowledge_graph(self, patterns, relationships, practices, compatibility):
        """保存知识图谱"""
        print("\n💾 保存知识图谱...")
        
        graph_file = f"{self.base_dir}/knowledge_graph/complete_graph.json"
        os.makedirs(os.path.dirname(graph_file), exist_ok=True)
        
        graph_data = {
            'version': '1.0.0',
            'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
            'statistics': {
                'total_nodes': len(self.nodes),
                'community_nodes': len(self.community_nodes),
                'workflow_patterns': len(patterns),
                'node_relationships': len(relationships),
                'best_practices': len(practices)
            },
            'workflow_patterns': patterns,
            'node_relationships': relationships,
            'best_practices': practices,
            'compatibility': compatibility
        }
        
        with open(graph_file, 'w', encoding='utf-8') as f:
            json.dump(graph_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 知识图谱已保存")
        print(f"   文件: {graph_file}")
        print(f"   大小: {os.path.getsize(graph_file) / 1024:.2f} KB")
    
    def run(self):
        """执行完整构建"""
        print("="*60)
        print("🧠 节点知识图谱构建系统")
        print("="*60)
        print("\n包含:")
        print("  ✓ 工作流模式")
        print("  ✓ 节点关系")
        print("  ✓ 最佳实践")
        print("  ✓ 兼容性规则")
        print("\n" + "="*60 + "\n")
        
        # 构建各个部分
        patterns = self.build_workflow_patterns()
        relationships = self.build_node_relationships()
        practices = self.build_best_practices()
        compatibility = self.build_node_compatibility()
        
        # 保存
        self.save_knowledge_graph(patterns, relationships, practices, compatibility)
        
        print("\n" + "="*60)
        print("✅ 知识图谱构建完成！")
        print("="*60)
        print(f"📊 统计:")
        print(f"  - 官方节点: {len(self.nodes)}")
        print(f"  - 社区节点: {len(self.community_nodes)}")
        print(f"  - 工作流模式: {len(patterns)}")
        print(f"  - 节点关系: {len(relationships)}")
        print(f"  - 最佳实践: {len(practices)}")
        print("="*60 + "\n")


if __name__ == "__main__":
    builder = NodeKnowledgeGraph()
    builder.run()

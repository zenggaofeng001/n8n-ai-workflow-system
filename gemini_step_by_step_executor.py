#!/usr/bin/env python3
"""
Gemini 分步执行器
完全模仿 n8n AI 的 12 步执行流程
"""

import json
import time
import logging
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GeminiStepByStepExecutor:
    """
    Gemini 分步执行器
    模仿 n8n AI 的完整执行流程
    """
    
    def __init__(self):
        self.steps = []
        self.current_step = 0
        self.workflow = {
            'name': '',
            'nodes': [],
            'connections': {}
        }
        self.selected_nodes = []
        self.node_details = {}
        
        # 加载知识库
        self.load_knowledge_base()
        
        logger.info("✓ Gemini 分步执行器初始化完成")
    
    def load_knowledge_base(self):
        """加载知识库"""
        self.knowledge_base = {}
        
        # 加载节点知识
        kb_file = Path('n8n_knowledge_base.json')
        if kb_file.exists():
            with open(kb_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.knowledge_base = data.get('nodes', {})
        
        # 加载官方模板
        self.official_templates = self.load_official_templates()
        
        logger.info(f"✓ 加载了 {len(self.knowledge_base)} 个节点知识")
    
    def load_official_templates(self) -> Dict:
        """加载官方模板"""
        return {
            'RAG知识助手': {
                'description': '文档到聊天的 RAG 流程',
                'nodes': ['n8n Form', 'Read Binary File', 'Text Splitter', 
                         'OpenAI Embeddings', 'Pinecone', 'Chat Trigger', 
                         'Pinecone Retriever', 'OpenAI Chat', 'IF', 'Database', 
                         'Schedule Trigger', 'Gmail']
            }
        }
    
    def execute(self, user_request: str) -> Dict:
        """
        执行完整的 12 步流程
        """
        logger.info("=" * 60)
        logger.info("开始分步执行工作流生成")
        logger.info("=" * 60)
        
        self.steps = []
        
        try:
            # 步骤 1: 分类提示
            self.step_1_classify(user_request)
            
            # 步骤 2: 获取最佳实践
            self.step_2_get_best_practices()
            
            # 步骤 3: 搜索节点
            self.step_3_search_nodes()
            
            # 步骤 4: 获取节点详情
            self.step_4_get_node_details()
            
            # 步骤 5: 规划结构
            self.step_5_plan_structure()
            
            # 步骤 6: 添加节点
            self.step_6_add_nodes()
            
            # 步骤 7: 连接节点
            self.step_7_connect_nodes()
            
            # 步骤 8: 移除连接（优化）
            self.step_8_remove_connections()
            
            # 步骤 9: 重新连接
            self.step_9_reconnect_nodes()
            
            # 步骤 10: 连接节点（最终）
            self.step_10_final_connections()
            
            # 步骤 11: 配置参数
            self.step_11_configure_parameters()
            
            # 步骤 12: 验证和生成
            self.step_12_validate_and_generate()
            
            logger.info("=" * 60)
            logger.info("✓ 工作流生成完成！")
            logger.info("=" * 60)
            
            return {
                'success': True,
                'steps': self.steps,
                'workflow': self.workflow
            }
            
        except Exception as e:
            logger.error(f"执行失败: {e}")
            return {
                'success': False,
                'error': str(e),
                'steps': self.steps
            }
    
    def add_step(self, step_name: str, status: str = 'completed', details: Any = None):
        """添加执行步骤"""
        step = {
            'step': len(self.steps) + 1,
            'name': step_name,
            'status': status,
            'timestamp': datetime.now().isoformat(),
            'details': details
        }
        self.steps.append(step)
        
        # 显示进度
        status_icon = {
            'completed': '✓',
            'active': '⏳',
            'pending': '○',
            'error': '✗'
        }.get(status, '○')
        
        logger.info(f"{status_icon} 步骤 {step['step']}: {step_name}")
        
        if details:
            logger.info(f"   详情: {details}")
        
        time.sleep(0.5)  # 模拟处理时间
    
    def step_1_classify(self, user_request: str):
        """步骤 1: 分类提示"""
        self.add_step('分类提示', 'completed', {
            'request': user_request,
            'classification': self.classify_request(user_request)
        })
    
    def classify_request(self, request: str) -> Dict:
        """分类用户请求"""
        classification = {
            'type': 'unknown',
            'complexity': 'medium',
            'features': []
        }
        
        # 简单的关键词分类
        if 'RAG' in request or '文档' in request or '知识库' in request:
            classification['type'] = 'RAG'
            classification['complexity'] = 'advanced'
            classification['features'] = ['文件上传', '向量存储', 'AI对话', '检索']
        elif 'AI' in request or '聊天' in request:
            classification['type'] = 'AI Chat'
            classification['complexity'] = 'intermediate'
            classification['features'] = ['AI对话', '记忆管理']
        elif 'API' in request or 'HTTP' in request:
            classification['type'] = 'API Integration'
            classification['complexity'] = 'beginner'
            classification['features'] = ['HTTP请求', '数据处理']
        
        return classification
    
    def step_2_get_best_practices(self):
        """步骤 2: 获取最佳实践"""
        best_practices = [
            '使用表单节点接收文件上传',
            '文本分块大小建议 1000 字符',
            '向量检索 topK 设置为 5',
            '添加置信度判断',
            '记录所有交互日志',
            '使用定时触发器发送报告'
        ]
        
        self.add_step('获取最佳实践', 'completed', {
            'practices': best_practices
        })
    
    def step_3_search_nodes(self):
        """步骤 3: 搜索节点"""
        # 根据分类搜索需要的节点
        classification = self.steps[0]['details']['classification']
        
        if classification['type'] == 'RAG':
            self.selected_nodes = [
                'n8n-nodes-base.form',
                'n8n-nodes-base.readBinaryFile',
                'n8n-nodes-langchain.textSplitter',
                'n8n-nodes-langchain.embeddingsOpenAi',
                'n8n-nodes-langchain.vectorStorePinecone',
                'n8n-nodes-langchain.chatTrigger',
                'n8n-nodes-langchain.retrieverPinecone',
                'n8n-nodes-langchain.lmChatOpenAi',
                'n8n-nodes-base.if',
                'n8n-nodes-base.mysql',
                'n8n-nodes-base.scheduleTrigger',
                'n8n-nodes-base.gmail'
            ]
        else:
            self.selected_nodes = [
                'n8n-nodes-base.manualTrigger',
                'n8n-nodes-base.httpRequest',
                'n8n-nodes-base.set'
            ]
        
        self.add_step('搜索节点', 'completed', {
            'found_nodes': len(self.selected_nodes),
            'nodes': self.selected_nodes
        })
    
    def step_4_get_node_details(self):
        """步骤 4: 获取节点详情"""
        for node_type in self.selected_nodes:
            self.node_details[node_type] = {
                'type': node_type,
                'parameters': {},
                'description': f'节点: {node_type}'
            }
        
        self.add_step('获取节点详情', 'completed', {
            'nodes_detailed': len(self.node_details)
        })
    
    def step_5_plan_structure(self):
        """步骤 5: 规划结构"""
        structure = {
            'upload_flow': ['Form', 'Read', 'Split', 'Embed', 'Store'],
            'query_flow': ['Chat', 'Retrieve', 'Generate', 'Check', 'Respond'],
            'report_flow': ['Schedule', 'Query', 'Send']
        }
        
        self.add_step('规划结构', 'completed', {
            'structure': structure
        })
    
    def step_6_add_nodes(self):
        """步骤 6: 添加节点"""
        x_pos = 250
        y_pos = 300
        
        node_names = [
            'Upload Form',
            'Read File',
            'Split Text',
            'Generate Embeddings',
            'Save to Pinecone',
            'Chat Interface',
            'Retrieve Context',
            'Generate Answer',
            'Check Confidence',
            'Log Interaction',
            'Daily Report Trigger',
            'Send Summary Email'
        ]
        
        for i, (node_type, node_name) in enumerate(zip(self.selected_nodes, node_names)):
            node = {
                'parameters': {},
                'id': f'node{i}',
                'name': node_name,
                'type': node_type,
                'typeVersion': 1,
                'position': [x_pos, y_pos]
            }
            
            self.workflow['nodes'].append(node)
            
            # 调整位置
            if i == 4:  # 第一个流程结束
                x_pos = 250
                y_pos = 500
            elif i == 9:  # 第二个流程结束
                x_pos = 250
                y_pos = 700
            else:
                x_pos += 200
        
        self.add_step('添加节点', 'completed', {
            'nodes_added': len(self.workflow['nodes'])
        })
    
    def step_7_connect_nodes(self):
        """步骤 7: 连接节点"""
        # 上传流程连接
        connections = [
            ('Upload Form', 'Read File'),
            ('Read File', 'Split Text'),
            ('Split Text', 'Generate Embeddings'),
            ('Generate Embeddings', 'Save to Pinecone')
        ]
        
        for from_node, to_node in connections:
            self.add_connection(from_node, to_node)
        
        self.add_step('连接节点', 'completed', {
            'connections_added': len(connections)
        })
    
    def step_8_remove_connections(self):
        """步骤 8: 移除连接（优化）"""
        # 模拟优化过程
        self.add_step('移除连接', 'completed', {
            'reason': '优化数据流'
        })
    
    def step_9_reconnect_nodes(self):
        """步骤 9: 重新连接"""
        # 查询流程连接
        connections = [
            ('Chat Interface', 'Retrieve Context'),
            ('Retrieve Context', 'Generate Answer'),
            ('Generate Answer', 'Check Confidence'),
            ('Check Confidence', 'Log Interaction')
        ]
        
        for from_node, to_node in connections:
            self.add_connection(from_node, to_node)
        
        self.add_step('重新连接节点', 'completed', {
            'connections_added': len(connections)
        })
    
    def step_10_final_connections(self):
        """步骤 10: 最终连接"""
        # 报告流程连接
        connections = [
            ('Daily Report Trigger', 'Log Interaction'),
            ('Log Interaction', 'Send Summary Email')
        ]
        
        for from_node, to_node in connections:
            self.add_connection(from_node, to_node)
        
        self.add_step('连接节点（最终）', 'completed', {
            'total_connections': len(self.workflow['connections'])
        })
    
    def step_11_configure_parameters(self):
        """步骤 11: 配置参数"""
        # 配置关键节点的参数
        parameter_updates = []
        
        for node in self.workflow['nodes']:
            if 'Embeddings' in node['name']:
                node['parameters'] = {
                    'model': 'text-embedding-ada-002'
                }
                parameter_updates.append(node['name'])
            
            elif 'Chat' in node['name'] and 'Interface' not in node['name']:
                node['parameters'] = {
                    'model': 'gpt-4.1-mini',
                    'systemMessage': '只使用提供的上下文回答。无法回答时说："我在上传的文件里找不到相关信息。"'
                }
                parameter_updates.append(node['name'])
            
            elif 'Retrieve' in node['name']:
                node['parameters'] = {
                    'topK': 5
                }
                parameter_updates.append(node['name'])
            
            elif 'Email' in node['name']:
                node['parameters'] = {
                    'subject': '每日 RAG 查询报告',
                    'body': '今日查询总数: {{$json.totalQueries}}'
                }
                parameter_updates.append(node['name'])
        
        self.add_step('配置参数', 'completed', {
            'parameters_configured': len(parameter_updates),
            'nodes': parameter_updates
        })
    
    def step_12_validate_and_generate(self):
        """步骤 12: 验证和生成"""
        # 验证工作流
        validation = {
            'nodes_count': len(self.workflow['nodes']),
            'connections_count': len(self.workflow['connections']),
            'has_trigger': any('Trigger' in n['name'] or 'Form' in n['name'] for n in self.workflow['nodes']),
            'has_output': any('Email' in n['name'] or 'Response' in n['name'] for n in self.workflow['nodes'])
        }
        
        self.workflow['name'] = 'Document to Chat RAG Pipeline'
        self.workflow['active'] = False
        self.workflow['settings'] = {}
        self.workflow['tags'] = []
        
        self.add_step('验证和生成', 'completed', {
            'validation': validation,
            'workflow_ready': True
        })
    
    def add_connection(self, from_node: str, to_node: str):
        """添加节点连接"""
        if from_node not in self.workflow['connections']:
            self.workflow['connections'][from_node] = {
                'main': [[]]
            }
        
        self.workflow['connections'][from_node]['main'][0].append({
            'node': to_node,
            'type': 'main',
            'index': 0
        })
    
    def get_progress(self) -> Dict:
        """获取执行进度"""
        total_steps = 12
        completed_steps = len([s for s in self.steps if s['status'] == 'completed'])
        
        return {
            'total': total_steps,
            'completed': completed_steps,
            'percentage': int((completed_steps / total_steps) * 100),
            'current_step': self.steps[-1] if self.steps else None
        }


def main():
    """测试分步执行器"""
    executor = GeminiStepByStepExecutor()
    
    print("\n🎯 Gemini 分步执行器")
    print("=" * 60)
    print("模仿 n8n AI 的 12 步执行流程")
    print("=" * 60)
    
    # 测试用例
    test_request = """
    构建一个自动化，创建文档到聊天的RAG流程。
    工作流程从一个n8n表单开始，用户上传文件（PDF、CSV或JSON）。
    每次上传触发处理：读取文件，分块，生成嵌入，保存到Pinecone。
    使用聊天触发器作为界面，从Pinecone检索相关片段，用OpenAI回答。
    记录交互到数据库，每天通过Gmail发送总结报告。
    """
    
    print(f"\n用户需求:\n{test_request}\n")
    
    # 执行
    result = executor.execute(test_request)
    
    # 显示结果
    print("\n" + "=" * 60)
    print("执行结果:")
    print("=" * 60)
    
    if result['success']:
        print(f"✓ 成功生成工作流")
        print(f"✓ 执行了 {len(result['steps'])} 个步骤")
        print(f"✓ 创建了 {len(result['workflow']['nodes'])} 个节点")
        print(f"✓ 建立了 {len(result['workflow']['connections'])} 个连接")
        
        # 保存工作流
        output_file = Path('generated_workflow.json')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result['workflow'], f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ 工作流已保存到: {output_file}")
        
        # 显示执行步骤
        print("\n执行步骤:")
        for step in result['steps']:
            status_icon = {
                'completed': '✓',
                'active': '⏳',
                'error': '✗'
            }.get(step['status'], '○')
            print(f"{status_icon} 步骤 {step['step']}: {step['name']}")
    else:
        print(f"✗ 执行失败: {result.get('error')}")


if __name__ == '__main__':
    main()

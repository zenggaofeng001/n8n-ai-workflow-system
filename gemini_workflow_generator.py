#!/usr/bin/env python3
"""
Gemini 工作流生成器
学习 Claude + n8n-MCP 的方法，用 Gemini 实现
核心：完整节点库 + MCP 工具 + 自然语言生成
"""

import json
import os
import requests
from pathlib import Path
import logging
from typing import Dict, List, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GeminiWorkflowGenerator:
    """
    Gemini 工作流生成器
    模仿 Claude + n8n-MCP 的工作方式
    """
    
    def __init__(self, gemini_api_url='http://localhost:8010', n8n_api_url='http://localhost:5679/api/v1'):
        self.gemini_api = gemini_api_url
        self.n8n_api = n8n_api_url
        
        # 加载完整的节点知识库
        self.nodes_knowledge = self.load_nodes_knowledge()
        
        # 加载官方 AI 模板（从截图学习）
        self.official_ai_templates = self.load_official_ai_templates()
        
        # 构建 Gemini 的系统提示词（模仿 Claude 的方式）
        self.system_prompt = self.build_system_prompt()
        
        logger.info("✓ Gemini 工作流生成器初始化完成")
        logger.info(f"✓ 加载了 {len(self.nodes_knowledge)} 个节点的知识")
        logger.info(f"✓ 加载了 {len(self.official_ai_templates)} 个官方 AI 模板")
    
    def load_nodes_knowledge(self) -> Dict:
        """
        加载完整的节点知识库
        这是 Claude 能生成工作流的关键 - 它知道所有节点的用法
        """
        knowledge_base = {}
        
        # 1. 优先加载官方同步的知识库（最新最准确）
        official_nodes = Path('complete_knowledge_base/official_nodes/all_nodes.json')
        if official_nodes.exists():
            with open(official_nodes, 'r', encoding='utf-8') as f:
                data = json.load(f)
                knowledge_base['official_nodes'] = data.get('nodes', {})
                logger.info(f"✓ 加载官方节点库: {data.get('total_nodes', 0)} 个节点")
        
        # 2. 加载官方模板
        official_templates = Path('complete_knowledge_base/workflow_templates/all_templates.json')
        if official_templates.exists():
            with open(official_templates, 'r', encoding='utf-8') as f:
                data = json.load(f)
                knowledge_base['official_templates'] = data.get('templates', {})
                logger.info(f"✓ 加载官方模板: {len(data.get('templates', {}))} 个")
        
        # 3. 加载最佳实践
        best_practices = Path('complete_knowledge_base/best_practices/all_practices.json')
        if best_practices.exists():
            with open(best_practices, 'r', encoding='utf-8') as f:
                data = json.load(f)
                knowledge_base['best_practices'] = data.get('practices', [])
                logger.info(f"✓ 加载最佳实践: {len(data.get('practices', []))} 条")
        
        # 4. 加载使用场景
        use_cases = Path('complete_knowledge_base/use_cases/all_cases.json')
        if use_cases.exists():
            with open(use_cases, 'r', encoding='utf-8') as f:
                data = json.load(f)
                knowledge_base['use_cases'] = data.get('cases', [])
                logger.info(f"✓ 加载使用场景: {len(data.get('cases', []))} 个")
        
        # 5. 后备：加载基础节点库
        if not knowledge_base.get('official_nodes'):
            base_file = Path('n8n_knowledge_base.json')
            if base_file.exists():
                with open(base_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    knowledge_base.update(data.get('nodes', {}))
                    logger.info("✓ 使用基础节点库（后备）")
        
        # 6. 加载 AI 功能文档
        ai_file = Path('knowledge_base/n8n_ai_features.json')
        if ai_file.exists():
            with open(ai_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                ai_features = data.get('n8n_ai_capabilities', {}).get('features', {})
                knowledge_base['ai_features'] = ai_features
        
        return knowledge_base
    
    def load_official_ai_templates(self) -> Dict:
        """
        加载官方 AI 模板（从 n8n 官方界面学习）
        """
        templates = {
            '发票处理管理': {
                'name': 'Invoice Processing Management',
                'description': '自动处理邮件中的发票',
                'nodes': [
                    {'type': 'n8n-nodes-base.emailTrigger', 'name': 'Email Trigger'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Extract Invoice Data'},
                    {'type': 'n8n-nodes-base.mysql', 'name': 'Save to Database'},
                    {'type': 'n8n-nodes-base.email', 'name': 'Send Confirmation'}
                ],
                'difficulty': 'Advanced'
            },
            'AI总结邮件': {
                'name': 'AI Email Summarization',
                'description': '使用 AI 自动总结邮件内容',
                'nodes': [
                    {'type': 'n8n-nodes-base.emailTrigger', 'name': 'Email Trigger'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Summarize Email'},
                    {'type': 'n8n-nodes-base.slack', 'name': 'Send to Slack'}
                ],
                'difficulty': 'Beginner'
            },
            '每日新闻摘要': {
                'name': 'Daily News Summary',
                'description': '每天自动获取和总结新闻',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Daily Trigger'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Fetch News'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Summarize News'},
                    {'type': 'n8n-nodes-base.email', 'name': 'Send Summary'}
                ],
                'difficulty': 'Intermediate'
            },
            '每日天气预报': {
                'name': 'Daily Weather Forecast',
                'description': '每天发送天气预报',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Daily Trigger'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Weather'},
                    {'type': 'n8n-nodes-base.slack', 'name': 'Send to Slack'}
                ],
                'difficulty': 'Beginner'
            },
            'RAG知识助手': {
                'name': 'RAG Knowledge Assistant',
                'description': '基于知识库的智能问答',
                'nodes': [
                    {'type': 'n8n-nodes-langchain.chatTrigger', 'name': 'Chat Trigger'},
                    {'type': 'n8n-nodes-langchain.vectorStore', 'name': 'Search Knowledge'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Generate Answer'},
                    {'type': 'n8n-nodes-langchain.respond', 'name': 'Send Response'}
                ],
                'difficulty': 'Advanced'
            },
            'YouTube视频总结': {
                'name': 'YouTube Video Summary',
                'description': '自动总结 YouTube 视频内容',
                'nodes': [
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Video'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Summarize Video'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format Output'}
                ],
                'difficulty': 'Intermediate'
            },
            '多代理研究工作流': {
                'name': 'Multi-Agent Research Workflow',
                'description': '多个 AI 代理协作研究',
                'nodes': [
                    {'type': 'n8n-nodes-base.manualTrigger', 'name': 'Start'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Research Agent'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Analysis Agent'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Summary Agent'}
                ],
                'difficulty': 'Advanced'
            },
            '线索资格审查': {
                'name': 'Lead Qualification',
                'description': '自动审查销售线索',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Receive Lead'},
                    {'type': 'n8n-nodes-langchain.agent', 'name': 'Qualify Lead'},
                    {'type': 'n8n-nodes-base.if', 'name': 'Check Score'},
                    {'type': 'n8n-nodes-base.slack', 'name': 'Notify Sales'}
                ],
                'difficulty': 'Intermediate'
            }
        }
        
        return templates
    
    def build_system_prompt(self) -> str:
        """
        构建 Gemini 的系统提示词
        模仿 Claude 的方式：完整的节点知识 + 生成规则
        """
        
        # 提取所有节点的简要信息
        nodes_summary = []
        for node_name, node_info in self.nodes_knowledge.items():
            if isinstance(node_info, dict) and 'name' in node_info:
                summary = f"- {node_info.get('displayName', node_name)}: {node_info.get('description', '')}"
                nodes_summary.append(summary)
        
        nodes_text = '\n'.join(nodes_summary[:50])  # 前50个节点
        
        system_prompt = f"""你是 n8n 工作流生成专家，拥有完整的 n8n 节点知识库。

# 你的能力

1. **完整的节点知识**
你知道 n8n 的所有节点及其用法：
{nodes_text}

2. **工作流生成流程**（学习自 Claude + n8n-MCP）

步骤 1: 理解需求
- 分析用户的自然语言描述
- 识别关键动作和数据流
- 确定触发条件

步骤 2: 选择节点
- 根据需求选择合适的节点
- 考虑节点的输入输出
- 确保节点之间能正确连接

步骤 3: 配置参数
- 为每个节点生成正确的参数
- 使用表达式连接数据 ({{$json.field}})
- 设置认证和凭证

步骤 4: 建立连接
- 确定节点之间的连接关系
- 处理分支和条件
- 确保数据流正确

步骤 5: 生成 JSON
- 生成标准的 n8n 工作流 JSON
- 包含所有必要字段
- 验证 JSON 格式

步骤 6: 优化和验证
- 检查错误处理
- 添加最佳实践
- 提供使用说明

# n8n 工作流 JSON 结构

{{
  "name": "工作流名称",
  "nodes": [
    {{
      "parameters": {{}},
      "id": "唯一ID",
      "name": "节点名称",
      "type": "n8n-nodes-base.节点类型",
      "typeVersion": 1,
      "position": [x, y]
    }}
  ],
  "connections": {{
    "节点名称": {{
      "main": [[{{"node": "下一个节点", "type": "main", "index": 0}}]]
    }}
  }},
  "active": false,
  "settings": {{}},
  "tags": []
}}

# 常用节点类型

## 触发器
- n8n-nodes-base.scheduleTrigger: 定时触发
- n8n-nodes-base.webhook: Webhook 触发
- n8n-nodes-base.manualTrigger: 手动触发

## 核心节点
- n8n-nodes-base.httpRequest: HTTP 请求
- n8n-nodes-base.set: 设置数据
- n8n-nodes-base.code: 自定义代码
- n8n-nodes-base.if: 条件判断
- n8n-nodes-base.switch: 多路分支

## AI 节点
- n8n-nodes-langchain.agent: AI Agent
- n8n-nodes-langchain.chainLlm: LLM Chain
- n8n-nodes-langchain.toolMcp: MCP Client Tool

## 数据库
- n8n-nodes-base.mysql: MySQL
- n8n-nodes-base.postgres: PostgreSQL
- n8n-nodes-base.mongodb: MongoDB

## 通信
- n8n-nodes-base.slack: Slack
- n8n-nodes-base.telegram: Telegram
- n8n-nodes-base.email: Email

# 响应格式

你必须以 JSON 格式返回，包含：

{{
  "understanding": "对需求的理解",
  "workflow": {{
    "name": "工作流名称",
    "nodes": [...],
    "connections": {{...}}
  }},
  "explanation": "工作流说明",
  "next_steps": ["使用步骤1", "使用步骤2"]
}}

# 示例

用户: "每天早上8点从API获取数据并发送到Slack"

你的响应:
{{
  "understanding": "需要创建一个定时工作流，每天早上8点触发，调用API获取数据，然后发送到Slack频道",
  "workflow": {{
    "name": "每日数据同步到Slack",
    "nodes": [
      {{
        "parameters": {{
          "rule": {{
            "interval": [{{
              "field": "cronExpression",
              "expression": "0 8 * * *"
            }}]
          }}
        }},
        "id": "schedule1",
        "name": "Schedule Trigger",
        "type": "n8n-nodes-base.scheduleTrigger",
        "typeVersion": 1.2,
        "position": [250, 300]
      }},
      {{
        "parameters": {{
          "method": "GET",
          "url": "https://api.example.com/data",
          "authentication": "genericCredentialType",
          "genericAuthType": "httpHeaderAuth"
        }},
        "id": "http1",
        "name": "HTTP Request",
        "type": "n8n-nodes-base.httpRequest",
        "typeVersion": 4.2,
        "position": [450, 300]
      }},
      {{
        "parameters": {{
          "channel": "#general",
          "text": "今日数据：{{{{$json.data}}}}"
        }},
        "id": "slack1",
        "name": "Slack",
        "type": "n8n-nodes-base.slack",
        "typeVersion": 2.2,
        "position": [650, 300]
      }}
    ],
    "connections": {{
      "Schedule Trigger": {{
        "main": [[{{"node": "HTTP Request", "type": "main", "index": 0}}]]
      }},
      "HTTP Request": {{
        "main": [[{{"node": "Slack", "type": "main", "index": 0}}]]
      }}
    }}
  }},
  "explanation": "这个工作流使用 Schedule Trigger 每天早上8点触发，通过 HTTP Request 节点获取API数据，最后用 Slack 节点发送到 #general 频道。",
  "next_steps": [
    "1. 配置 API 的认证信息",
    "2. 设置 Slack 凭证",
    "3. 测试工作流",
    "4. 激活工作流"
  ]
}}

现在，请根据用户的需求生成 n8n 工作流。
"""
        
        return system_prompt
    
    def generate_workflow(self, user_request: str) -> Dict:
        """
        根据用户需求生成工作流
        这是核心功能 - 模仿 Claude 的生成方式
        """
        logger.info(f"生成工作流: {user_request}")
        
        try:
            # 调用 Gemini API
            response = self.call_gemini(user_request)
            
            # 解析响应
            workflow_data = self.parse_gemini_response(response)
            
            # 验证工作流
            validated = self.validate_workflow(workflow_data)
            
            return validated
            
        except Exception as e:
            logger.error(f"生成工作流失败: {e}")
            return {
                'error': str(e),
                'fallback': self.generate_simple_workflow(user_request)
            }
    
    def call_gemini(self, user_request: str) -> str:
        """调用 Gemini API"""
        try:
            # 构建完整的提示词
            full_prompt = f"{self.system_prompt}\n\n用户需求: {user_request}"
            
            # 调用 Gemini
            response = requests.post(
                f'{self.gemini_api}/generate',
                json={
                    'prompt': full_prompt,
                    'temperature': 0.3,  # 较低的温度以获得更确定的输出
                    'max_tokens': 4000
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get('text', '')
            else:
                raise Exception(f"Gemini API 错误: {response.status_code}")
                
        except Exception as e:
            logger.error(f"调用 Gemini 失败: {e}")
            # 使用本地生成作为后备
            return self.local_generate(user_request)
    
    def local_generate(self, user_request: str) -> str:
        """
        本地生成（当 Gemini API 不可用时）
        使用规则和模板
        """
        logger.info("使用本地生成器")
        
        # 简单的关键词匹配
        keywords = {
            'api': 'httpRequest',
            'webhook': 'webhook',
            'schedule': 'scheduleTrigger',
            'slack': 'slack',
            'email': 'email',
            'database': 'mysql',
            'code': 'code'
        }
        
        detected_nodes = []
        for keyword, node_type in keywords.items():
            if keyword in user_request.lower():
                detected_nodes.append(node_type)
        
        # 生成简单的工作流
        workflow = {
            'understanding': f'检测到需要使用: {", ".join(detected_nodes)}',
            'workflow': self.build_simple_workflow(detected_nodes),
            'explanation': '这是基于关键词匹配生成的基础工作流',
            'next_steps': ['请根据实际需求调整参数', '添加错误处理', '测试工作流']
        }
        
        return json.dumps(workflow, ensure_ascii=False)
    
    def build_simple_workflow(self, node_types: List[str]) -> Dict:
        """构建简单工作流"""
        nodes = []
        connections = {}
        
        x_pos = 250
        for i, node_type in enumerate(node_types):
            node_id = f"node{i}"
            node_name = node_type.replace('Trigger', ' Trigger').title()
            
            node = {
                'parameters': {},
                'id': node_id,
                'name': node_name,
                'type': f'n8n-nodes-base.{node_type}',
                'typeVersion': 1,
                'position': [x_pos, 300]
            }
            
            nodes.append(node)
            
            # 连接到下一个节点
            if i < len(node_types) - 1:
                connections[node_name] = {
                    'main': [[{'node': node_types[i+1].replace('Trigger', ' Trigger').title(), 'type': 'main', 'index': 0}]]
                }
            
            x_pos += 200
        
        return {
            'name': '自动生成的工作流',
            'nodes': nodes,
            'connections': connections
        }
    
    def parse_gemini_response(self, response: str) -> Dict:
        """解析 Gemini 的响应"""
        try:
            # 尝试提取 JSON
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            else:
                return json.loads(response)
        except:
            logger.error("无法解析 Gemini 响应")
            return {'error': '解析失败', 'raw_response': response}
    
    def validate_workflow(self, workflow_data: Dict) -> Dict:
        """验证工作流数据"""
        if 'workflow' not in workflow_data:
            return workflow_data
        
        workflow = workflow_data['workflow']
        
        # 验证必要字段
        if 'nodes' not in workflow or not workflow['nodes']:
            workflow_data['warnings'] = ['工作流没有节点']
        
        if 'connections' not in workflow:
            workflow['connections'] = {}
        
        # 添加默认字段
        if 'name' not in workflow:
            workflow['name'] = '未命名工作流'
        
        workflow.setdefault('active', False)
        workflow.setdefault('settings', {})
        workflow.setdefault('tags', [])
        
        return workflow_data
    
    def create_workflow_in_n8n(self, workflow_data: Dict) -> Dict:
        """在 n8n 中创建工作流"""
        try:
            workflow = workflow_data.get('workflow', {})
            
            response = requests.post(
                f'{self.n8n_api}/workflows',
                json=workflow,
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code in [200, 201]:
                created = response.json()
                logger.info(f"✓ 工作流已创建: {created.get('id')}")
                return {
                    'success': True,
                    'workflow_id': created.get('id'),
                    'workflow': created
                }
            else:
                logger.error(f"创建失败: {response.status_code}")
                return {
                    'success': False,
                    'error': response.text
                }
                
        except Exception as e:
            logger.error(f"创建工作流失败: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def generate_from_template(self, template_name: str) -> Dict:
        """
        从官方模板快速生成工作流
        """
        if template_name not in self.official_ai_templates:
            return {'error': f'模板 {template_name} 不存在'}
        
        template = self.official_ai_templates[template_name]
        logger.info(f"使用模板: {template['name']}")
        
        # 构建工作流
        workflow = {
            'name': template['name'],
            'nodes': [],
            'connections': {}
        }
        
        x_pos = 250
        for i, node_info in enumerate(template['nodes']):
            node = {
                'parameters': {},
                'id': f'node{i}',
                'name': node_info['name'],
                'type': node_info['type'],
                'typeVersion': 1,
                'position': [x_pos, 300]
            }
            
            workflow['nodes'].append(node)
            
            # 连接到下一个节点
            if i < len(template['nodes']) - 1:
                workflow['connections'][node_info['name']] = {
                    'main': [[{
                        'node': template['nodes'][i+1]['name'],
                        'type': 'main',
                        'index': 0
                    }]]
                }
            
            x_pos += 200
        
        return {
            'understanding': f"使用官方模板: {template['description']}",
            'workflow': workflow,
            'explanation': f"这是基于 n8n 官方推荐的 {template_name} 模板",
            'difficulty': template['difficulty'],
            'next_steps': [
                '配置节点参数',
                '设置认证信息',
                '测试工作流',
                '激活工作流'
            ]
        }
    
    def generate_and_create(self, user_request: str) -> Dict:
        """
        完整流程：生成并创建工作流
        这是对外的主要接口
        """
        logger.info("=" * 60)
        logger.info(f"用户需求: {user_request}")
        logger.info("=" * 60)
        
        # 1. 生成工作流
        workflow_data = self.generate_workflow(user_request)
        
        if 'error' in workflow_data:
            return workflow_data
        
        # 2. 在 n8n 中创建
        result = self.create_workflow_in_n8n(workflow_data)
        
        # 3. 返回完整结果
        return {
            'understanding': workflow_data.get('understanding'),
            'workflow': workflow_data.get('workflow'),
            'explanation': workflow_data.get('explanation'),
            'next_steps': workflow_data.get('next_steps'),
            'creation_result': result
        }


def main():
    """测试工作流生成器"""
    generator = GeminiWorkflowGenerator()
    
    print("\n🧠 Gemini 工作流生成器")
    print("=" * 60)
    print("学习 Claude + n8n-MCP 的方法")
    print("用 Gemini 实现自然语言生成工作流")
    print("=" * 60)
    
    print("\n选择模式:")
    print("1. 使用官方快捷模板")
    print("2. 自定义需求生成")
    
    mode = input("\n请选择模式 (1-2): ").strip()
    
    if mode == '1':
        # 显示官方模板
        print("\n📋 官方快捷模板:")
        templates = list(generator.official_ai_templates.keys())
        for i, template_name in enumerate(templates, 1):
            template = generator.official_ai_templates[template_name]
            print(f"{i}. {template_name} - {template['description']} [{template['difficulty']}]")
        
        choice = input(f"\n请选择模板 (1-{len(templates)}): ").strip()
        
        try:
            template_name = templates[int(choice) - 1]
            result = generator.generate_from_template(template_name)
            
            # 显示结果
            print("\n" + "=" * 60)
            print(f"生成结果: {template_name}")
            print("=" * 60)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            
            # 询问是否创建
            create = input("\n是否在 n8n 中创建此工作流? (y/n): ").strip().lower()
            if create == 'y':
                creation_result = generator.create_workflow_in_n8n(result)
                print("\n创建结果:")
                print(json.dumps(creation_result, indent=2, ensure_ascii=False))
        
        except (ValueError, IndexError):
            print("无效选择")
    
    elif mode == '2':
        # 自定义需求
        test_cases = [
            "每天早上8点从API获取数据并发送到Slack",
            "创建一个Webhook接收数据并存储到MySQL",
            "使用AI分析文本并发送邮件通知"
        ]
        
        print("\n选择测试用例:")
        for i, case in enumerate(test_cases, 1):
            print(f"{i}. {case}")
        print("4. 自定义输入")
        
        choice = input("\n请选择 (1-4): ").strip()
        
        if choice in ['1', '2', '3']:
            user_request = test_cases[int(choice) - 1]
        elif choice == '4':
            user_request = input("输入你的需求: ").strip()
        else:
            print("无效选择")
            return
        
        # 生成工作流
        result = generator.generate_and_create(user_request)
        
        # 显示结果
        print("\n" + "=" * 60)
        print("生成结果:")
        print("=" * 60)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    
    else:
        print("无效选择")


if __name__ == '__main__':
    main()

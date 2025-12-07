#!/usr/bin/env python3
"""
n8n AI 助手后端服务 (DeepSeek 版)
提供 AI 对话、工作流操作、Docker 管理
"""

from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import docker
import requests
import json
import os
import logging
import time
from typing import List, Dict, Any

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 配置
N8N_API_URL = os.getenv('N8N_API_URL', 'http://localhost:5679/api/v1')

# AI 模型配置
AI_PROVIDER = os.getenv('AI_PROVIDER', 'deepseek')
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY', '')
DEEPSEEK_API_URL = os.getenv('DEEPSEEK_API_URL', 'https://api.deepseek.com/chat/completions')
DEEPSEEK_MODEL = os.getenv('DEEPSEEK_MODEL', 'deepseek-chat')

# ==================== 知识库全局变量 ====================

from pathlib import Path

KNOWLEDGE_BASE_PATH = Path("complete_knowledge_base")
ALL_NODES_KNOWLEDGE = {}
BEST_PRACTICES = {}

# Docker 客户端
try:
    docker_client = docker.from_env()
    logger.info("✅ Docker 客户端连接成功")
    if '添加' in message and '节点' in message:
        node_type = 'HTTP Request'
        if 'webhook' in message.lower(): node_type = 'Webhook'
        
        return json.dumps({
            "response": f"好的，我会帮你添加一个 {node_type} 节点。",
            "actions": [{
                "type": "add_node",
                "params": {
                    "type": f"n8n-nodes-base.{node_type.lower().replace(' ', '')}",
                    "name": node_type,
                    "position": [400, 300]
                },
                "description": f"添加 {node_type} 节点"
            }]
        }, ensure_ascii=False)
    
    return json.dumps({
        "response": "我理解了。你可以试试：添加一个 HTTP 节点。",
        "actions": []
    }, ensure_ascii=False)

def build_prompt(message: str, context: Dict, history: List) -> str:
    system_prompt = """你是 n8n 工作流的 AI 助手。你的任务是：
1. 理解用户的自然语言指令
2. 分析当前工作流状态
3. 提供清晰的回复和具体的操作步骤
4. 生成结构化的操作指令

当用户要求操作节点时，你需要返回 JSON 格式的操作指令。
可用的操作类型：add_node, delete_node, update_node, connect_nodes, optimize_workflow

示例回复格式：
{
  "response": "好的，我会帮你添加一个 HTTP Request 节点。",
  "actions": [
    {
      "type": "add_node",
      "params": {
        "type": "n8n-nodes-base.httpRequest",
        "name": "HTTP Request",
        "position": [400, 300]
      },
      "description": "添加 HTTP Request 节点"
    }
  ]
}
"""
    return f"{system_prompt}\n\n用户指令: {message}\n\n请以 JSON 格式返回。"

def parse_ai_response(ai_response: str, context: Dict) -> tuple:
    try:
        # 清理 markdown 代码块
        if "```json" in ai_response:
            ai_response = ai_response.split("```json")[1].split("```")[0]
        elif "```" in ai_response:
            ai_response = ai_response.split("```")[1].split("```")[0]
            
        data = json.loads(ai_response)
        return data.get('response', ''), data.get('actions', [])
    except:
        return ai_response, []

# ==================== API 路由 ====================

@app.route('/ai/chat', methods=['POST'])
def ai_chat():
    """AI 对话接口"""
    try:
        data = request.json
        message = data.get('message', '')
        context = data.get('context', {})
        history = data.get('history', [])
        
        prompt = build_prompt(message, context, history)
        ai_response = call_ai_api(prompt)
        response_text, actions = parse_ai_response(ai_response, context)
        
        return jsonify({
            'response': response_text,
            'actions': actions,
            'context': context
        })
    except Exception as e:
        logger.error(f"AI 对话错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/generate-stream', methods=['POST'])
def generate_workflow_stream():
    """工作流生成接口"""
    try:
        data = request.json
        prompt = data.get('prompt', '')
        
        logger.info(f"收到工作流生成请求: {prompt}")

        # === P0 UPGRADE: Step 1 - 获取最佳实践 ===
        relevant_practices = get_best_practices_for_intent(prompt)
        logger.info(f"📚 获取到{len(relevant_practices)}个相关最佳实践")
        
        # === P0 UPGRADE: Step 2 - 生成规划 ===
        plan = generate_workflow_plan(prompt, relevant_practices)
        logger.info(f"📝 生成规划: {plan.get('workflow_structure')}")
        
        # === P0 UPGRADE: Step 3 - 基于规划生成工作流 ===
        
        # 1. 获取工作流分析数据（最佳实践）
        try:
            analysis_response = requests.get("http://localhost:8011/ai/analyze-workflows")
            workflow_analysis = analysis_response.json() if analysis_response.status_code == 200 else None
        except:
            workflow_analysis = None
            logger.warning("无法获取工作流分析数据，使用默认prompt")

        # 2. 获取可用节点信息
        try:
            nodes_response = requests.get("http://localhost:8011/ai/get-node-info")
            available_nodes = nodes_response.json() if nodes_response.status_code == 200 else None
        except:
            available_nodes = None

        # 3. 构建增强的 System Prompt（包含规划）
        system_prompt = f"""你是 n8n 工作流生成专家。请严格按照以下规划生成工作流。

工作流规划:
{json.dumps(plan, indent=2, ensure_ascii=False)}

用户需求: {prompt}
"""

        # 添加从真实工作流学习到的最佳实践
        if workflow_analysis:
            system_prompt += f"""
**从 {workflow_analysis.get('total_workflows', 0)} 个真实工作流中学到的最佳实践**:

1. **常用节点类型**:
{json.dumps(workflow_analysis.get('node_usage_stats', {}), indent=2, ensure_ascii=False)}

2. **常见节点序列模式**:
{json.dumps(workflow_analysis.get('common_node_sequences', [])[:3], indent=2, ensure_ascii=False)}

3. **建议**: 平均每个工作流包含 {workflow_analysis.get('average_nodes_per_workflow', 3):.0f} 个节点
"""

        # 添加可用节点信息
        if available_nodes:
            system_prompt += f"""
**可用的节点类型**:
- 触发器: {', '.join(available_nodes.get('nodes', {}).get('triggers', [])[:5])}
- 动作节点: {', '.join(available_nodes.get('nodes', {}).get('actions', [])[:8])}
- 集成: {', '.join(available_nodes.get('nodes', {}).get('integrations', [])[:5])}
"""

        system_prompt += """
**输出要求：**
1. **必须**返回一个合法的 JSON 对象。
2. JSON 结构必须包含 `nodes` (数组) 和 `connections` (对象)。
3. 不要包含 markdown 格式（如 ```json ... ```），直接返回 JSON 字符串。
4. 节点类型必须是 n8n 的标准节点类型（例如 `n8n-nodes-base.httpRequest`, `n8n-nodes-base.cron`, `n8n-nodes-base.emailSend` 等）。
5. 必须包含一个 `Start` 节点 (`n8n-nodes-base.start`) 或合适的触发器节点。
6. 遵循上述规划中的节点序列。

**JSON 示例结构：**
{
  "name": "Generated Workflow",
  "nodes": [
    {
      "parameters": {},
      "name": "Start",
      "type": "n8n-nodes-base.start",
      "typeVersion": 1,
      "position": [250, 300]
    },
    {
      "parameters": { "url": "https://api.example.com" },
      "name": "HTTP Request",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 3,
      "position": [450, 300]
    }
  ],
  "connections": {
    "Start": {
      "main": [
        [
          {
            "node": "HTTP Request",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  }
}
"""
        
        # 组合 Prompt
        full_prompt = f"{system_prompt}\n\n用户指令: {prompt}\n\n请生成对应的工作流 JSON："

        # 调用 AI（支持提供商选择）
        provider = data.get('provider')  # 可以从请求中指定提供商
        ai_response_text = call_ai_with_provider(full_prompt, provider)
        
        # 解析 AI 响应
        try:
            # 尝试清理可能存在的 Markdown 标记
            clean_json = ai_response_text.strip()
            if clean_json.startswith("```json"):
                clean_json = clean_json[7:]
            if clean_json.startswith("```"):
                clean_json = clean_json[3:]
            if clean_json.endswith("```"):
                clean_json = clean_json[:-3]
            
            workflow = json.loads(clean_json.strip())
            
            # 确保基本结构存在
            if "nodes" not in workflow:
                workflow["nodes"] = []
            if "connections" not in workflow:
                workflow["connections"] = {}
            if "name" not in workflow:
                workflow["name"] = "AI Generated Workflow"
                
            # 强制设置为非激活状态
            workflow["active"] = False
            
            return jsonify({
                "workflow": workflow,
                "steps": ["理解需求", "设计流程", "生成配置"],
                "explanation": "已根据您的描述生成工作流"
            })
            
        except json.JSONDecodeError as e:
            logger.error(f"AI 响应解析失败: {e}\n响应内容: {ai_response_text}")
            return jsonify({'error': 'AI 生成了无效的 JSON 格式', 'raw_response': ai_response_text}), 500

    except Exception as e:
        logger.error(f"生成失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/analyze-workflows', methods=['GET'])
def analyze_existing_workflows():
    """分析现有工作流，提取最佳实践"""
    try:
        # 获取所有工作流
        headers = {}
        n8n_api_key = os.getenv('N8N_API_KEY')
        if n8n_api_key:
            headers['X-N8N-API-KEY'] = n8n_api_key
        
        response = requests.get(f"{N8N_API_URL}/workflows", headers=headers)
        
        if response.status_code != 200:
            return jsonify({'error': '无法获取工作流列表'}), 500
        
        workflows = response.json().get('data', [])
        logger.info(f"获取到 {len(workflows)} 个工作流")
        
        # 分析模式
        analysis = {
            "total_workflows": len(workflows),
            "common_patterns": [],
            "node_usage_stats": {},
            "average_nodes_per_workflow": 0,
            "common_node_sequences": []
        }
        
        total_nodes = 0
        node_types = {}
        node_sequences = []
        
        for workflow in workflows:
            nodes = workflow.get('nodes', [])
            total_nodes += len(nodes)
            
            # 统计节点类型使用频率
            for node in nodes:
                node_type = node.get('type', 'unknown')
                node_types[node_type] = node_types.get(node_type, 0) + 1
            
            # 提取节点序列（前3个节点）
            if len(nodes) >= 3:
                sequence = [n.get('type') for n in nodes[:3]]
                node_sequences.append(sequence)
        
        analysis['average_nodes_per_workflow'] = total_nodes / len(workflows) if len(workflows) > 0 else 0
        analysis['node_usage_stats'] = dict(sorted(node_types.items(), key=lambda x: x[1], reverse=True)[:10])
        
        # 找出最常见的节点序列
        from collections import Counter
        sequence_counter = Counter([tuple(seq) for seq in node_sequences])
        analysis['common_node_sequences'] = [
            {"sequence": list(seq), "count": count} 
            for seq, count in sequence_counter.most_common(5)
        ]
        
        # 提取常见模式描述
        analysis['common_patterns'] = [
            f"最常用节点: {list(node_types.keys())[0] if node_types else 'N/A'}",
            f"平均节点数: {analysis['average_nodes_per_workflow']:.1f}",
            f"工作流总数: {len(workflows)}"
        ]
        
        logger.info(f"工作流分析完成: {analysis}")
        return jsonify(analysis)
        
    except Exception as e:
        logger.error(f"分析工作流失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/get-node-info', methods=['GET'])
def get_available_nodes():
    """获取n8n可用节点信息（通过API）"""
    try:
        # 尝试从n8n API获取节点信息
        # 注意：标准n8n API可能不直接提供节点列表
        # 这里我们返回一个基于常见节点的列表
        
        common_nodes = {
            "triggers": [
                "n8n-nodes-base.cron",
                "n8n-nodes-base.webhook",
                "n8n-nodes-base.manualTrigger",
                "n8n-nodes-base.emailTrigger"
            ],
            "actions": [
                "n8n-nodes-base.httpRequest",
                "n8n-nodes-base.code",
                "n8n-nodes-base.emailSend",
                "n8n-nodes-base.if",
                "n8n-nodes-base.set",
                "n8n-nodes-base.function"
            ],
            "integrations": [
                "n8n-nodes-base.gmail",
                "n8n-nodes-base.googleSheets",
                "n8n-nodes-base.slack",
                "n8n-nodes-base.notion",
                "n8n-nodes-base.github"
            ],
            "data": [
                "n8n-nodes-base.splitInBatches",
                "n8n-nodes-base.merge",
                "n8n-nodes-base.itemLists"
            ]
        }
        
        return jsonify({
            "nodes": common_nodes,
            "total": sum(len(v) for v in common_nodes.values()),
            "note": "基于常见节点的列表。完整节点信息需要MCP集成。"
        })
        
    except Exception as e:
        logger.error(f"获取节点信息失败: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== P0升级: 最佳实践与规划 ====================

def search_nodes_in_knowledge_base(query):
    """在543节点知识库中搜索"""
    if not ALL_NODES_KNOWLEDGE:
        logger.warning("知识库未加载")
        return []
    
    query_lower = query.lower()
    results = []
    
    for node_name, node_data in ALL_NODES_KNOWLEDGE.items():
        # 搜索节点名称、描述、分类
        if (query_lower in node_name.lower() or 
            query_lower in node_data.get('displayName', '').lower() or
            query_lower in node_data.get('description', '').lower()):
            
            results.append({
                "name": node_name,
                "displayName": node_data.get('displayName'),
                "description": node_data.get('description'),
                "category": node_data.get('category'),
                "parameters": node_data.get('parameters', {}),
                "usage_guide": node_data.get('usage_guide')
            })
    
    logger.info(f"搜索'{query}'找到{len(results)}个节点")
    return results[:10]  # 返回前10个结果

def get_best_practices_for_intent(user_intent):
    """根据用户意图获取相关最佳实践"""
    if not BEST_PRACTICES:
        logger.warning("最佳实践库未加载")
        return []
    
    keywords = user_intent.lower().split()
    relevant_practices = []
    
    # 关键词映射
    keyword_map = {
        'rag': ['ai_patterns', 'mcp_workflows'],
        '邮件': ['email_notification'],
        '数据': ['data_etl'],
        'api': ['api_monitor'],
        'webhook': ['webhook_processor'],
        'ai': ['ai_patterns', 'workflow_patterns'],
        'langchain': ['ai_patterns']
    }
    
    for keyword in keywords:
        if keyword in keyword_map:
            for practice_key in keyword_map[keyword]:
                if practice_key in BEST_PRACTICES:
                    relevant_practices.append({
                        "type": practice_key,
                        "data": BEST_PRACTICES[practice_key]
                    })
    
    logger.info(f"为意图'{user_intent}'找到{len(relevant_practices)}个最佳实践")
    return relevant_practices

def generate_workflow_plan(prompt, best_practices_list):
    """生成工作流规划 (P0功能)"""
    
    # 构建最佳实践摘要
    practices_summary = ""
    if best_practices_list:
        practices_summary = "相关最佳实践:\n"
        for practice in best_practices_list[:3]:  # 最多3个
            practices_summary += f"- {practice['type']}\n"
    
    planning_prompt = f"""作为n8n工作流规划专家，请分析需求并制定详细计划。

用户需求: {prompt}

{practices_summary}

请返回JSON格式的规划：
{{
  "workflow_structure": "工作流整体结构描述（一句话）",
  "node_sequence": ["节点类型1", "节点类型2", "节点类型3"],
  "connections_plan": [
    {{"from": "节点1", "to": "节点2", "description": "数据流说明"}}
  ],
  "key_parameters": {{
    "节点名": {{"参数名": "建议值", "reason": "原因"}}
  }},
  "reasoning": "为什么这样设计的原因"
}}

只返回JSON，不要其他内容。"""
    
    try:
        plan_text = call_ai_with_provider(planning_prompt)
        
        # 清理响应
        plan_text = plan_text.strip()
        if plan_text.startswith('```json'):
            plan_text = plan_text[7:]
        if plan_text.startswith('```'):
            plan_text = plan_text[3:]
        if plan_text.endswith('```'):
            plan_text = plan_text[:-3]
        plan_text = plan_text.strip()
        
        plan = json.loads(plan_text)
        logger.info(f"✅ 生成规划成功: {plan.get('workflow_structure')}")
        return plan
    except Exception as e:
        logger.error(f"规划生成失败: {e}")
        return {
            "workflow_structure": "基础工作流",
            "node_sequence": ["Start"],
            "connections_plan": [],
            "key_parameters": {},
            "reasoning": "使用默认规划"
        }

def validate_workflow(workflow):
    """验证工作流完整性 (P0功能)"""
    errors = []
    warnings = []
    suggestions = []
    
    nodes = workflow.get('nodes', [])
    connections = workflow.get('connections', {})
    
    # 验证1: 检查必要节点
    if not nodes:
        errors.append("工作流没有节点")
        return {"valid": False, "errors": errors, "warnings": [], "suggestions": []}
    
    # 验证2: 检查孤立节点
    connected_nodes = set()
    for source, targets in connections.items():
        connected_nodes.add(source)
        if isinstance(targets, dict):
            for target_list in targets.get('main', []):
                if isinstance(target_list, list):
                    for target in target_list:
                        if isinstance(target, dict):
                            connected_nodes.add(target.get('node', ''))
    
    node_names = {node.get('name', '') for node in nodes}
    isolated = node_names - connected_nodes - {'Start', 'Manual Trigger'}  # 触发器可以孤立
    if isolated:
        warnings.append(f"发现孤立节点: {', '.join(isolated)}")
    
    # 验证3: 参数完整性检查
    for node in nodes:
        node_type = node.get('type', '')
        parameters = node.get('parameters', {})
        node_name = node.get('name', '')
        
        # 检查HTTP请求节点
        if 'httpRequest' in node_type and not parameters.get('url'):
            warnings.append(f"节点 '{node_name}' 缺少URL参数")
        
        # 检查必需参数
        if not parameters:
            warnings.append(f"节点 '{node_name}' 没有配置参数")
    
    # 建议: 错误处理
    has_error_handler = any('error' in node.get('name', '').lower() or 
                           'error' in node.get('type', '').lower() 
                           for node in nodes)
    if not has_error_handler and len(nodes) > 3:
        suggestions.append("建议添加错误处理节点 (Error Trigger)")
    
    # 建议: 节点数量
    if len(nodes) > 15:
        suggestions.append("工作流较复杂，建议考虑拆分为多个子工作流")
    
    is_valid = len(errors) == 0
    
    logger.info(f"验证完成: valid={is_valid}, errors={len(errors)}, warnings={len(warnings)}")
    
    return {
        "valid": is_valid,
        "errors": errors,
        "warnings": warnings,
        "suggestions": suggestions
    }

# ==================== Phase 1: 节点级智能调试 + 深度学习系统 ====================

from datetime import datetime
import requests
from bs4 import BeautifulSoup

# 智能知识库存储
LEARNED_NODE_INSIGHTS = {}  # 节点学习心得
WORKFLOW_CASE_INSIGHTS = {}  # 工作流案例心得  
PROMPT_PATTERNS = {}  # 提示词模式库

def fetch_official_node_docs(node_type):
    """获取节点官方文档（使用本地Docker容器）"""
    try:
        # n8n节点文档URL模式
        node_name = node_type.replace('n8n-nodes-base.', '')
        doc_url = f"https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.{node_name}/"
        
        logger.info(f"📖 正在通过crawl4ai抓取官方文档: {doc_url}")
        
        # 使用本地crawl4ai-rovodev Docker容器抓取
        crawl4ai_url = "http://localhost:11235/crawl"  # crawl4ai默认端口
        
        try:
            crawl_response = requests.post(
                crawl4ai_url,
                json={
                    "urls": [doc_url],
                    "word_count_threshold": 10,
                    "extraction_strategy": "NoExtractionStrategy",
                    "chunking_strategy": "RegexChunking"
                },
                timeout=30
            )
            
            if crawl_response.status_code == 200:
                crawl_data = crawl_response.json()
                
                # 解析抓取结果
                if crawl_data.get('results') and len(crawl_data['results']) > 0:
                    result = crawl_data['results'][0]
                    markdown_content = result.get('markdown', '')
                    
                    # 从markdown提取关键信息
                    docs = {
                        "url": doc_url,
                        "title": node_name,
                        "description": "",
                        "parameters": {},
                        "examples": [],
                        "best_practices": [],
                        "markdown_content": markdown_content[:1000]  # 保存前1000字符
                    }
                    
                    logger.info(f"✅ 通过crawl4ai成功获取官方文档")
                    return docs
                else:
                    logger.warning("crawl4ai返回空结果")
            else:
                logger.warning(f"crawl4ai请求失败: {crawl_response.status_code}")
        
        except requests.exceptions.ConnectionError:
            logger.warning("⚠️  crawl4ai-rovodev容器未运行，尝试直接抓取")
        except Exception as e:
            logger.warning(f"crawl4ai抓取失败: {e}，尝试直接抓取")
        
        # 降级方案：直接抓取（如果Docker容器不可用）
        try:
            response = requests.get(doc_url, timeout=10)
            if response.status_code == 200:
                from bs4 import BeautifulSoup
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # 提取关键信息
                docs = {
                    "url": doc_url,
                    "title": soup.find('h1').text if soup.find('h1') else node_name,
                    "description": "",
                    "parameters": {},
                    "examples": [],
                    "best_practices": []
                }
                
                # 提取参数说明
                param_sections = soup.find_all('h3')
                for section in param_sections:
                    if 'parameter' in section.text.lower():
                        param_desc = section.find_next('p')
                        if param_desc:
                            docs["parameters"][section.text] = param_desc.text
                
                # 提取示例
                code_blocks = soup.find_all('code')
                for code in code_blocks[:3]:
                    docs["examples"].append(code.text)
                
                logger.info(f"✅ 直接抓取成功")
                return docs
        except Exception as e:
            logger.error(f"直接抓取也失败: {e}")
        
        return None
            
    except Exception as e:
        logger.error(f"获取官方文档失败: {e}")
        return None

def learn_from_node_usage(node_type, node_params, workflow_context, success=True):
    """从节点使用中学习并记录心得"""
    
    if node_type not in LEARNED_NODE_INSIGHTS:
        LEARNED_NODE_INSIGHTS[node_type] = {
            "successful_configs": [],
            "failed_configs": [],
            "common_patterns": [],
            "insights": [],
            "last_updated": datetime.now().isoformat()
        }
    
    # 记录配置
    config_record = {
        "parameters": node_params,
        "context": workflow_context,
        "timestamp": datetime.now().isoformat(),
        "success": success
    }
    
    if success:
        LEARNED_NODE_INSIGHTS[node_type]["successful_configs"].append(config_record)
    else:
        LEARNED_NODE_INSIGHTS[node_type]["failed_configs"].append(config_record)
    
    # 如果有足够数据，使用AI总结心得
    if len(LEARNED_NODE_INSIGHTS[node_type]["successful_configs"]) >= 3:
        insights = generate_node_insights(node_type, LEARNED_NODE_INSIGHTS[node_type])
        LEARNED_NODE_INSIGHTS[node_type]["insights"] = insights

def generate_node_insights(node_type, learning_data):
    """AI总结节点使用心得"""
    
    prompt = f"""作为n8n专家，总结{node_type}节点的使用心得：

成功案例数: {len(learning_data['successful_configs'])}
失败案例数: {len(learning_data['failed_configs'])}

成功配置示例:
{json.dumps(learning_data['successful_configs'][:5], indent=2, ensure_ascii=False)}

请总结：
1. 这个节点最常用于什么场景？
2. 参数设置有什么规律和技巧？
3. 为什么要这么设置？背后的逻辑是什么？
4. 有哪些常见错误需要避免？
5. 与其他节点配合的最佳实践？

用简洁的中文列出3-5条核心心得。
"""
    
    try:
        insights_text = call_ai_api(prompt)
        return insights_text.strip().split('\n')
    except:
        return ["暂无心得"]

@app.route('/ai/analyze-node-deep', methods=['POST'])
def analyze_node_with_learning():
    """深度分析节点（含官方文档和学习心得）"""
    try:
        data = request.json
        node = data.get('node', {})
        workflow_context = data.get('workflow_context', {})
        
        node_type = node.get('type', '')
        node_name = node.get('name', '')
        node_params = node.get('parameters', {})
        
        logger.info(f"🧠 深度分析节点: {node_name} ({node_type})")
        
        # 1. 从543节点库获取基础信息
        node_info = ALL_NODES_KNOWLEDGE.get(node_type, {})
        
        # 2. 获取官方文档
        official_docs = fetch_official_node_docs(node_type)
        
        # 3. 获取学习心得
        learned_insights = LEARNED_NODE_INSIGHTS.get(node_type, {})
        
        # 4. 构建增强的分析prompt
        analysis_prompt = f"""作为n8n深度专家，全面分析此节点：

**节点配置**:
- 类型: {node_type}
- 名称: {node_name}
- 参数: {json.dumps(node_params, indent=2, ensure_ascii=False)}

**官方文档信息**:
{json.dumps(official_docs, indent=2, ensure_ascii=False) if official_docs else "暂无官方文档"}

**从543节点库**:
{json.dumps(node_info, indent=2, ensure_ascii=False)[:500]}

**我的学习心得** ({len(learned_insights.get('successful_configs', []))}个成功案例):
{json.dumps(learned_insights.get('insights', []), indent=2, ensure_ascii=False)}

**工作流上下文**:
{json.dumps(workflow_context, indent=2, ensure_ascii=False)}

请深度分析：
1. 当前配置是否符合官方文档建议？
2. 参数设置的原理和目的是什么？
3. 为什么要这么配置？（从业务逻辑角度）
4. 有哪些潜在风险和改进空间？
5. 基于历史成功案例，有什么优化建议？

返回JSON格式的深度分析报告：
{{
  "health_status": "healthy/warning/error",
  "configuration_score": 85,
  "official_compliance": "符合/部分符合/不符合",
  "deep_analysis": {{
    "parameter_purpose": {{"参数名": "为什么这么设置"}},
    "business_logic": "这个节点在工作流中的作用和原理",
    "optimization_potential": "优化潜力分析"
  }},
  "issues": [],
  "recommendations": [],
  "learning_notes": ["从这个配置学到的经验"]
}}
"""

        analysis_text = call_ai_api(analysis_prompt)
        
        # 解析响应
        analysis_text = analysis_text.strip()
        if analysis_text.startswith('```json'):
            analysis_text = analysis_text[7:]
        if analysis_text.startswith('```'):
            analysis_text = analysis_text[3:]
        if analysis_text.endswith('```'):
            analysis_text = analysis_text[:-3]
        
        result = json.loads(analysis_text.strip())
        
        # 添加元数据
        result['node_type'] = node_type
        result['official_docs_url'] = official_docs.get('url') if official_docs else None
        result['learning_data_points'] = len(learned_insights.get('successful_configs', []))
        
        logger.info(f"✅ 深度分析完成: {result.get('health_status')}")
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"深度分析失败: {e}")
        return jsonify({'error': str(e)}), 500

WORKFLOW_TEMPLATES = {
    "email_notification": {
        "name": "📧 邮件通知工作流",
        "description": "定时检查API并通过邮件发送通知",
        "category": "通知",
        "nodes": [
            {
                "parameters": {"rule": {"interval": [{"field": "hours", "hoursInterval": 1}]}},
                "name": "定时触发",
                "type": "n8n-nodes-base.cron",
                "typeVersion": 1,
                "position": [250, 300]
            },
            {
                "parameters": {"url": "https://api.example.com/status", "options": {}},
                "name": "HTTP Request",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 3,
                "position": [450, 300]
            },
            {
                "parameters": {
                    "fromEmail": "system@example.com",
                    "toEmail": "admin@example.com",
                    "subject": "系统状态通知",
                    "text": "={{$json}}"
                },
                "name": "发送邮件",
                "type": "n8n-nodes-base.emailSend",
                "typeVersion": 2,
                "position": [650, 300]
            }
        ],
        "connections": {
            "定时触发": {"main": [[{"node": "HTTP Request", "type": "main", "index": 0}]]},
            "HTTP Request": {"main": [[{"node": "发送邮件", "type": "main", "index": 0}]]}
        },
        "settings": {}
    },
    "webhook_processor": {
        "name": "🔔 Webhook 数据处理器",
        "description": "接收Webhook并处理数据存储到数据库",
        "category": "数据处理",
        "nodes": [
            {
                "parameters": {"path": "webhook", "responseMode": "responseNode", "options": {}},
                "name": "Webhook",
                "type": "n8n-nodes-base.webhook",
                "typeVersion": 1,
                "position": [250, 300]
            },
            {
                "parameters": {"jsCode": "// 数据处理\nreturn items.map(item => {\n  return {\n    json: {\n      ...item.json,\n      processed_at: new Date().toISOString()\n    }\n  };\n});"},
                "name": "数据处理",
                "type": "n8n-nodes-base.code",
                "typeVersion": 2,
                "position": [450, 300]
            },
            {
                "parameters": {"respondWith": "json", "responseBody": "={{ {\"success\": true, \"message\": \"Data received\"} }}"},
                "name": "Respond to Webhook",
                "type": "n8n-nodes-base.respondToWebhook",
                "typeVersion": 1,
                "position": [650, 300]
            }
        ],
        "connections": {
            "Webhook": {"main": [[{"node": "数据处理", "type": "main", "index": 0}]]},
            "数据处理": {"main": [[{"node": "Respond to Webhook", "type": "main", "index": 0}]]}
        },
        "settings": {}
    },
    "data_etl": {
        "name": "🔄 数据 ETL 工作流",
        "description": "从API提取数据、转换并加载到目标系统",
        "category": "数据同步",
        "nodes": [
            {
                "parameters": {},
                "name": "Start",
                "type": "n8n-nodes-base.start",
                "typeVersion": 1,
                "position": [250, 300]
            },
            {
                "parameters": {"url": "https://api.source.com/data", "options": {}},
                "name": "Extract Data",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 3,
                "position": [450, 300]
            },
            {
                "parameters": {"jsCode": "// 数据转换逻辑\nreturn items.map(item => ({\n  json: {\n    id: item.json.id,\n    name: item.json.name.toUpperCase(),\n    created: new Date().toISOString()\n  }\n}));"},
                "name": "Transform Data",
                "type": "n8n-nodes-base.code",
                "typeVersion": 2,
                "position": [650, 300]
            },
            {
                "parameters": {"url": "https://api.target.com/data", "method": "POST", "options": {}},
                "name": "Load to Target",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 3,
                "position": [850, 300]
            }
        ],
        "connections": {
            "Start": {"main": [[{"node": "Extract Data", "type": "main", "index": 0}]]},
            "Extract Data": {"main": [[{"node": "Transform Data", "type": "main", "index": 0}]]},
            "Transform Data": {"main": [[{"node": "Load to Target", "type": "main", "index": 0}]]}
        },
        "settings": {}
    },
    "content_scraper": {
        "name": "🕷️ 内容抓取器",
        "description": "定时抓取网页内容并保存",
        "category": "数据采集",
        "nodes": [
            {
                "parameters": {"rule": {"interval": [{"field": "hours", "hoursInterval": 6}]}},
                "name": "每6小时触发",
                "type": "n8n-nodes-base.cron",
                "typeVersion": 1,
                "position": [250, 300]
            },
            {
                "parameters": {"url": "https://example.com/news", "options": {}},
                "name": "获取页面",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 3,
                "position": [450, 300]
            },
            {
                "parameters": {"jsCode": "// 提取内容\nconst html = items[0].json.body;\n// TODO: 使用cheerio或类似库解析HTML\nreturn items;"},
                "name": "解析内容",
                "type": "n8n-nodes-base.code",
                "typeVersion": 2,
                "position": [650, 300]
            }
        ],
        "connections": {
            "每6小时触发": {"main": [[{"node": "获取页面", "type": "main", "index": 0}]]},
            "获取页面": {"main": [[{"node": "解析内容", "type": "main", "index": 0}]]}
        },
        "settings": {}
    },
    "api_monitor": {
        "name": "🔍 API 健康监控",
        "description": "定期检查API状态并在异常时发送告警",
        "category": "监控",
        "nodes": [
            {
                "parameters": {"rule": {"interval": [{"field": "minutes", "minutesInterval": 5}]}},
                "name": "每5分钟检查",
                "type": "n8n-nodes-base.cron",
                "typeVersion": 1,
                "position": [250, 300]
            },
            {
                "parameters": {"url": "https://api.example.com/health", "options": {}},
                "name": "健康检查",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 3,
                "position": [450, 300]
            },
            {
                "parameters": {
                    "conditions": {
                        "number": [{"value1": "={{$json.statusCode}}", "operation": "notEqual", "value2": 200}]
                    }
                },
                "name": "IF 状态异常",
                "type": "n8n-nodes-base.if",
                "typeVersion": 1,
                "position": [650, 300]
            },
            {
                "parameters": {
                    "fromEmail": "monitor@example.com",
                    "toEmail": "admin@example.com",
                    "subject": "⚠️ API 异常告警",
                    "text": "API 状态异常，请立即检查！"
                },
                "name": "发送告警",
                "type": "n8n-nodes-base.emailSend",
                "typeVersion": 2,
                "position": [850, 250]
            }
        ],
        "connections": {
            "每5分钟检查": {"main": [[{"node": "健康检查", "type": "main", "index": 0}]]},
            "健康检查": {"main": [[{"node": "IF 状态异常", "type": "main", "index": 0}]]},
            "IF 状态异常": {"main": [[{"node": "发送告警", "type": "main", "index": 0}]]}
        },
        "settings": {}
    }
}

@app.route('/ai/templates', methods=['GET'])
def list_templates():
    """获取模板列表"""
    templates_list = []
    for template_id, template in WORKFLOW_TEMPLATES.items():
        templates_list.append({
            "id": template_id,
            "name": template["name"],
            "description": template["description"],
            "category": template.get("category", "其他")
        })
    return jsonify({"templates": templates_list})

@app.route('/ai/templates/<template_id>', methods=['GET'])
def get_template(template_id):
    """获取指定模板"""
    if template_id in WORKFLOW_TEMPLATES:
        template = WORKFLOW_TEMPLATES[template_id].copy()
        template["active"] = False
        return jsonify(template)
    return jsonify({"error": "模板不存在"}), 404

@app.route('/ai/build-node', methods=['POST'])
def build_node():
    """AI 节点生成器"""
    try:
        data = request.json
        description = data.get('description', '')
        
        logger.info(f"收到节点生成请求: {description}")
        
        system_prompt = """你是 n8n 节点配置专家。根据用户描述生成单个节点的完整配置。

**输出要求：**
1. 必须返回合法的 JSON 对象
2. 包含 name, type, parameters, position 字段
3. 不要包含 markdown 格式
4. type 必须是 n8n 标准节点类型（如 n8n-nodes-base.httpRequest）
5. parameters 包含该节点的具体配置

**JSON 示例：**
{
  "name": "HTTP Request",
  "type": "n8n-nodes-base.httpRequest",
  "typeVersion": 3,
  "parameters": {
    "url": "https://api.example.com",
    "method": "GET"
  },
  "position": [450, 300]
}"""
        
        full_prompt = f"{system_prompt}\n\n用户描述: {description}\n\n请生成节点配置："
        
        ai_response = call_ai_api(full_prompt)
        
        # 清理和解析
        clean_json = ai_response.strip()
        if clean_json.startswith("```json"):
            clean_json = clean_json[7:]
        if clean_json.startswith("```"):
            clean_json = clean_json[3:]
        if clean_json.endswith("```"):
            clean_json = clean_json[:-3]
        
        node_config = json.loads(clean_json.strip())
        
        return jsonify({"node": node_config})
        
    except json.JSONDecodeError as e:
        logger.error(f"节点配置解析失败: {e}")
        return jsonify({'error': 'AI 生成了无效的节点配置', 'raw_response': ai_response}), 500
    except Exception as e:
        logger.error(f"节点生成失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/optimize', methods=['POST'])
def optimize_workflow():
    """工作流优化接口"""
    try:
        data = request.json
        workflow = data.get('workflow', {})
        
        logger.info("收到工作流优化请求")
        
        system_prompt = """你是 n8n 工作流优化专家。请分析用户提供的工作流 JSON，并提出优化建议。
关注点：
1. 性能优化（如减少不必要的执行）
2. 错误处理（是否缺少 Error Trigger）
3. 可读性（命名规范）
4. 安全性

请返回 Markdown 格式的建议列表。"""

        full_prompt = f"{system_prompt}\n\n工作流 JSON:\n{json.dumps(workflow, indent=2)}\n\n请给出优化建议："
        
        optimization_suggestions = call_ai_api(full_prompt)
        
        return jsonify({
            'suggestions': optimization_suggestions
        })
    except Exception as e:
        logger.error(f"优化失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/multi-agent-optimize', methods=['POST'])
def multi_agent_optimize():
    """多智能体协作优化"""
    try:
        data = request.json
        workflow = data.get('workflow', {})
        
        logger.info("收到多智能体优化请求")
        
        # 定义专家角色
        experts = [
            {
                "name": "性能优化专家",
                "role": "performance",
                "prompt": """你是性能优化专家。请从性能角度分析这个 n8n 工作流并提出具体建议。

关注点：
- 减少不必要的节点执行
- 优化数据处理逻辑
- 减少API调用次数
- 并行执行机会
- 缓存策略

请以 Markdown 列表形式返回3-5条具体建议。"""
            },
            {
                "name": "安全审计专家",
                "role": "security",
                "prompt": """你是安全审计专家。请从安全角度审查这个 n8n 工作流并提出具体建议。

关注点：
- 凭证管理（是否使用环境变量）
- 敏感数据处理
- 权限控制
- 错误日志安全
- 外部API调用安全

请以 Markdown 列表形式返回3-5条具体建议。"""
            },
            {
                "name": "代码质量专家",
                "role": "quality",
                "prompt": """你是代码质量专家。请从可维护性和最佳实践角度分析这个 n8n 工作流并提出具体建议。

关注点：
- 节点命名规范
- 工作流结构清晰度
- 错误处理完整性
- 注释和文档
- 可重用性

请以 Markdown 列表形式返回3-5条具体建议。"""
            }
        ]
        
        # 每个专家独立分析
        agent_analyses = []
        for expert in experts:
            full_prompt = f"{expert['prompt']}\n\n工作流 JSON:\n{json.dumps(workflow, indent=2, ensure_ascii=False)}\n\n请给出专业建议："
            
            try:
                analysis = call_ai_api(full_prompt)
                agent_analyses.append({
                    "expert": expert["name"],
                    "role": expert["role"],
                    "analysis": analysis
                })
            except Exception as e:
                logger.error(f"{expert['name']} 分析失败: {e}")
                agent_analyses.append({
                    "expert": expert["name"],
                    "role": expert["role"],
                    "analysis": f"分析失败: {str(e)}"
                })
        
        # 综合建议 (使用另一个AI汇总)
        summary_prompt = f"""以下是三位专家对 n8n 工作流的分析：

## {agent_analyses[0]['expert']}
{agent_analyses[0]['analysis']}

## {agent_analyses[1]['expert']}
{agent_analyses[1]['analysis']}

## {agent_analyses[2]['expert']}
{agent_analyses[2]['analysis']}

请综合这些建议，给出：
1. **优先级排序**（按重要性从高到低）
2. **快速改进项**（容易实施的）
3. **长期优化项**（需要较多工作的）

请以清晰的 Markdown 格式返回。"""
        
        try:
            summary = call_ai_api(summary_prompt)
        except Exception as e:
            logger.error(f"综合分析失败: {e}")
            summary = "综合分析失败"
        
        return jsonify({
            "expert_analyses": agent_analyses,
            "summary": summary
        })
        
    except Exception as e:
        logger.error(f"多智能体优化失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/explain', methods=['POST'])
def explain_node():
    """节点解释接口"""
    try:
        data = request.json
        node = data.get('node', {})
        
        logger.info(f"收到节点解释请求: {node.get('name')}")
        
        system_prompt = """你是 n8n 专家。请解释用户提供的节点配置。
请说明：
1. 这个节点的作用是什么？
2. 它的关键参数是如何配置的？
3. 它在工作流中通常用于什么场景？

请返回 Markdown 格式的解释。"""

        full_prompt = f"{system_prompt}\n\n节点 JSON:\n{json.dumps(node, indent=2)}\n\n请解释这个节点："
        
        explanation = call_ai_api(full_prompt)
        
        return jsonify({
            'explanation': explanation
        })
    except Exception as e:
        logger.error(f"解释失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/ai/debug', methods=['POST'])
def debug_workflow():
    """工作流除错接口"""
    try:
        data = request.json
        error_info = data.get('error', '')
        workflow_context = data.get('context', '')
        
        logger.info("收到除错请求")
        
        system_prompt = """你是 n8n 故障排查专家。请根据提供的错误信息和上下文，诊断问题原因并提供解决方案。
请返回 Markdown 格式的诊断报告，包含：
1. 问题原因分析
2. 具体的修复步骤
3. 相关的文档链接（如果有）"""

        full_prompt = f"{system_prompt}\n\n错误信息:\n{error_info}\n\n上下文:\n{workflow_context}\n\n请诊断问题："
        
        diagnosis = call_ai_api(full_prompt)
        
        return jsonify({
            'diagnosis': diagnosis
        })
    except Exception as e:
        logger.error(f"除错失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'provider': AI_PROVIDER})

if __name__ == '__main__':
    print(f"🚀 n8n AI 助手后端启动 (Provider: {AI_PROVIDER})")
    print(f"📍 地址: http://localhost:8011")
    app.run(host='0.0.0.0', port=8011, debug=False)

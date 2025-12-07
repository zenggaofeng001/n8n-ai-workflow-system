#!/usr/bin/env python3
"""
n8n AI 后端服务
提供完整的 AI 工作流创建、编辑、调试功能
"""

import os
import json
import logging
import requests
from typing import Dict, List, Any, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 配置
N8N_API = os.getenv('N8N_API', 'http://localhost:5679/api/v1')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.0-flash-exp')

# 初始化 Gemini
try:
    if GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
        gemini_client = genai
        logger.info(f"✓ Gemini 客户端初始化成功，模型: {GEMINI_MODEL}")
    else:
        gemini_client = None
        logger.warning("⚠️  GEMINI_API_KEY 未设置")
except Exception as e:
    logger.error(f"✗ Gemini 初始化失败: {e}")
    gemini_client = None

# 创建 FastAPI 应用
app = FastAPI(
    title="n8n AI Backend",
    description="n8n AI 工作流创建和管理服务",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 请求模型
class WorkflowRequest(BaseModel):
    prompt: str
    context: Optional[Dict[str, Any]] = None

class EditRequest(BaseModel):
    workflow_id: str
    prompt: str
    current_workflow: Dict[str, Any]

class DebugRequest(BaseModel):
    workflow_id: str

class ExplainRequest(BaseModel):
    node_type: str
    node_name: Optional[str] = None

class OptimizeRequest(BaseModel):
    workflow: Dict[str, Any]

# 响应模型
class WorkflowResponse(BaseModel):
    success: bool
    workflow: Optional[Dict[str, Any]] = None
    message: Optional[str] = None
    error: Optional[str] = None

# 加载节点知识库
def load_node_knowledge():
    """加载节点知识库"""
    knowledge = {}
    
    files = [
        'n8n-all-nodes.json',
        'n8n-langchain-nodes.json',
        'n8n_knowledge_base.json'
    ]
    
    for file in files:
        if os.path.exists(file):
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                if isinstance(data, list):
                    for node in data:
                        node_name = node.get('name', '')
                        if node_name:
                            knowledge[node_name] = node
                elif isinstance(data, dict):
                    if 'nodes' in data:
                        knowledge.update(data['nodes'])
                    else:
                        knowledge.update(data)
                
                logger.info(f"✓ 加载 {file}")
            except Exception as e:
                logger.error(f"✗ 加载 {file} 失败: {e}")
    
    logger.info(f"✓ 节点知识库加载完成: {len(knowledge)} 个节点")
    return knowledge

NODE_KNOWLEDGE = load_node_knowledge()

# AI 提示词模板
WORKFLOW_GENERATION_PROMPT = """你是一个 n8n 工作流专家。根据用户需求生成完整的 n8n 工作流 JSON。

用户需求: {prompt}

可用节点类型:
{available_nodes}

请生成一个完整的 n8n 工作流 JSON，包含:
1. name: 工作流名称
2. nodes: 节点数组，每个节点包含:
   - name: 节点名称
   - type: 节点类型
   - parameters: 节点参数
   - position: [x, y] 坐标
3. connections: 节点连接关系
4. active: false
5. settings: {{}}
6. tags: []

只返回 JSON，不要其他说明。
"""

WORKFLOW_EDIT_PROMPT = """你是一个 n8n 工作流专家。根据用户需求修改现有工作流。

当前工作流:
{current_workflow}

用户需求: {prompt}

请返回修改后的完整工作流 JSON。只返回 JSON，不要其他说明。
"""

NODE_EXPLANATION_PROMPT = """你是一个 n8n 专家。请详细解释这个节点的功能和用法。

节点类型: {node_type}
节点信息: {node_info}

请用简洁易懂的语言解释:
1. 这个节点是做什么的
2. 主要参数和配置
3. 常见使用场景
4. 使用建议
"""

OPTIMIZATION_PROMPT = """你是一个 n8n 工作流优化专家。分析这个工作流并提供优化建议。

工作流:
{workflow}

请提供:
1. 性能优化建议
2. 错误处理改进
3. 最佳实践建议
4. 可能的问题

以 JSON 数组格式返回，每个建议包含 title 和 description。
"""

@app.get("/")
async def root():
    """根路径"""
    return {
        "service": "n8n AI Backend",
        "version": "1.0.0",
        "status": "running",
        "gemini_available": gemini_client is not None,
        "nodes_loaded": len(NODE_KNOWLEDGE)
    }

@app.get("/health")
async def health():
    """健康检查"""
    return {
        "status": "ok",
        "gemini": gemini_client is not None,
        "nodes": len(NODE_KNOWLEDGE),
        "n8n_api": N8N_API
    }

@app.post("/api/generate-workflow", response_model=WorkflowResponse)
async def generate_workflow(request: WorkflowRequest):
    """生成工作流"""
    logger.info(f"生成工作流请求: {request.prompt}")
    
    if not gemini_client:
        raise HTTPException(status_code=500, detail="Gemini 未配置")
    
    try:
        # 准备可用节点列表
        available_nodes = "\n".join([
            f"- {name}: {info.get('displayName', name)}"
            for name, info in list(NODE_KNOWLEDGE.items())[:50]
        ])
        
        # 生成提示词
        prompt = WORKFLOW_GENERATION_PROMPT.format(
            prompt=request.prompt,
            available_nodes=available_nodes
        )
        
        # 调用 Gemini
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config={
                "temperature": 0.7,
                "max_output_tokens": 4096
            }
        )
        
        # 解析响应
        workflow_json = response.text.strip()
        
        # 清理 JSON（移除可能的 markdown 标记）
        if workflow_json.startswith('```'):
            workflow_json = workflow_json.split('```')[1]
            if workflow_json.startswith('json'):
                workflow_json = workflow_json[4:]
        
        workflow = json.loads(workflow_json)
        
        logger.info(f"✓ 工作流生成成功: {workflow.get('name')}")
        
        return WorkflowResponse(
            success=True,
            workflow=workflow,
            message="工作流生成成功"
        )
    
    except json.JSONDecodeError as e:
        logger.error(f"✗ JSON 解析失败: {e}")
        return WorkflowResponse(
            success=False,
            error=f"生成的工作流格式错误: {str(e)}"
        )
    
    except Exception as e:
        logger.error(f"✗ 生成工作流失败: {e}")
        return WorkflowResponse(
            success=False,
            error=str(e)
        )

@app.post("/api/edit-workflow", response_model=WorkflowResponse)
async def edit_workflow(request: EditRequest):
    """编辑工作流"""
    logger.info(f"编辑工作流请求: {request.workflow_id}")
    
    if not gemini_client:
        raise HTTPException(status_code=500, detail="Gemini 未配置")
    
    try:
        # 生成提示词
        prompt = WORKFLOW_EDIT_PROMPT.format(
            current_workflow=json.dumps(request.current_workflow, indent=2),
            prompt=request.prompt
        )
        
        # 调用 Gemini
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config={
                "temperature": 0.7,
                "max_output_tokens": 4096
            }
        )
        
        # 解析响应
        workflow_json = response.text.strip()
        
        # 清理 JSON
        if workflow_json.startswith('```'):
            workflow_json = workflow_json.split('```')[1]
            if workflow_json.startswith('json'):
                workflow_json = workflow_json[4:]
        
        workflow = json.loads(workflow_json)
        
        logger.info(f"✓ 工作流编辑成功")
        
        return WorkflowResponse(
            success=True,
            workflow=workflow,
            message="工作流编辑成功"
        )
    
    except Exception as e:
        logger.error(f"✗ 编辑工作流失败: {e}")
        return WorkflowResponse(
            success=False,
            error=str(e)
        )

@app.post("/api/debug-workflow")
async def debug_workflow(request: DebugRequest):
    """调试工作流"""
    logger.info(f"调试工作流: {request.workflow_id}")
    
    try:
        # 调用 n8n API 执行工作流
        response = requests.post(
            f"{N8N_API}/workflows/{request.workflow_id}/run",
            json={},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return {
                "success": True,
                "result": result
            }
        else:
            return {
                "success": False,
                "error": f"执行失败: HTTP {response.status_code}"
            }
    
    except Exception as e:
        logger.error(f"✗ 调试失败: {e}")
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/explain-node")
async def explain_node(request: ExplainRequest):
    """解释节点"""
    logger.info(f"解释节点: {request.node_type}")
    
    if not gemini_client:
        raise HTTPException(status_code=500, detail="Gemini 未配置")
    
    try:
        # 获取节点信息
        node_info = NODE_KNOWLEDGE.get(request.node_type, {})
        
        # 生成提示词
        prompt = NODE_EXPLANATION_PROMPT.format(
            node_type=request.node_type,
            node_info=json.dumps(node_info, indent=2)
        )
        
        # 调用 Gemini
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config={
                "temperature": 0.7,
                "max_output_tokens": 2048
            }
        )
        
        explanation = response.text.strip()
        
        return {
            "success": True,
            "explanation": explanation
        }
    
    except Exception as e:
        logger.error(f"✗ 解释节点失败: {e}")
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/optimize-workflow")
async def optimize_workflow(request: OptimizeRequest):
    """优化工作流"""
    logger.info("优化工作流请求")
    
    if not gemini_client:
        raise HTTPException(status_code=500, detail="Gemini 未配置")
    
    try:
        # 生成提示词
        prompt = OPTIMIZATION_PROMPT.format(
            workflow=json.dumps(request.workflow, indent=2)
        )
        
        # 调用 Gemini
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config={
                "temperature": 0.7,
                "max_output_tokens": 2048
            }
        )
        
        # 解析响应
        suggestions_json = response.text.strip()
        
        # 清理 JSON
        if suggestions_json.startswith('```'):
            suggestions_json = suggestions_json.split('```')[1]
            if suggestions_json.startswith('json'):
                suggestions_json = suggestions_json[4:]
        
        suggestions = json.loads(suggestions_json)
        
        return {
            "success": True,
            "suggestions": suggestions
        }
    
    except Exception as e:
        logger.error(f"✗ 优化分析失败: {e}")
        return {
            "success": False,
            "error": str(e)
        }

@app.get("/api/nodes")
async def get_nodes():
    """获取所有节点"""
    return {
        "success": True,
        "nodes": NODE_KNOWLEDGE,
        "count": len(NODE_KNOWLEDGE)
    }

@app.get("/api/search-nodes")
async def search_nodes(query: str):
    """搜索节点"""
    query_lower = query.lower()
    
    results = []
    for name, info in NODE_KNOWLEDGE.items():
        display_name = info.get('displayName', name).lower()
        description = info.get('description', '').lower()
        
        if query_lower in name.lower() or query_lower in display_name or query_lower in description:
            results.append({
                'name': name,
                'displayName': info.get('displayName', name),
                'description': info.get('description', ''),
                'icon': info.get('icon', '')
            })
    
    return {
        "success": True,
        "nodes": results,
        "count": len(results)
    }

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv('PORT', 8020))
    
    logger.info(f"启动 n8n AI Backend 服务...")
    logger.info(f"端口: {port}")
    logger.info(f"n8n API: {N8N_API}")
    logger.info(f"Gemini: {'✓' if gemini_client else '✗'}")
    logger.info(f"节点数: {len(NODE_KNOWLEDGE)}")
    
    uvicorn.run(app, host="0.0.0.0", port=port)

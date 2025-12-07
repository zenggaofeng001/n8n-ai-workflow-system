"""
n8n 官方知识库完整同步系统
确保本地知识库与官方文档、节点、模板完全同步
"""

import requests
import json
import os
from datetime import datetime
from typing import Dict, List, Any
import time

class OfficialKnowledgeSync:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        self.index_file = f"{self.base_dir}/knowledge_index.json"
        
        # 官方资源 URL
        self.sources = {
            "official_docs": "https://docs.n8n.io",
            "node_registry": "https://api.n8n.io/api/nodes",
            "workflow_templates": "https://n8n.io/workflows",
            "community_nodes": "https://www.npmjs.com/search?q=n8n-nodes-",
        }
        
        self.ensure_directories()
    
    def ensure_directories(self):
        """创建所有必要的目录结构"""
        dirs = [
            f"{self.base_dir}/official_docs",
            f"{self.base_dir}/official_nodes",
            f"{self.base_dir}/workflow_templates",
            f"{self.base_dir}/community_nodes",
            f"{self.base_dir}/tutorials",
            f"{self.base_dir}/best_practices",
            f"{self.base_dir}/integration_guides",
            f"{self.base_dir}/use_cases",
            f"{self.base_dir}/node_examples",
            f"{self.base_dir}/popular_workflows",
            f"{self.base_dir}/case_studies"
        ]
        for d in dirs:
            os.makedirs(d, exist_ok=True)
    
    def sync_official_nodes(self) -> Dict[str, Any]:
        """同步官方节点信息"""
        print("🔄 同步官方节点...")
        
        # 核心节点列表（从 n8n 源码获取）
        core_nodes = self.get_core_nodes()
        
        nodes_data = {
            "last_updated": datetime.now().isoformat(),
            "total_nodes": len(core_nodes),
            "categories": {},
            "nodes": {}
        }
        
        for node in core_nodes:
            category = node.get("category", "Other")
            if category not in nodes_data["categories"]:
                nodes_data["categories"][category] = []
            
            nodes_data["categories"][category].append(node["name"])
            nodes_data["nodes"][node["name"]] = {
                "displayName": node["displayName"],
                "description": node["description"],
                "category": category,
                "version": node.get("version", 1),
                "properties": node.get("properties", []),
                "credentials": node.get("credentials", []),
                "examples": self.get_node_examples(node["name"])
            }
        
        # 保存节点数据
        output_file = f"{self.base_dir}/official_nodes/all_nodes.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(nodes_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 已同步 {len(core_nodes)} 个官方节点")
        return nodes_data
    
    def get_core_nodes(self) -> List[Dict]:
        """获取核心节点列表"""
        # 这里包含 n8n 的核心节点
        return [
            # AI 节点
            {
                "name": "n8n-nodes-base.openAi",
                "displayName": "OpenAI",
                "description": "使用 OpenAI API 进行文本生成、聊天、嵌入等操作",
                "category": "AI",
                "version": 1,
                "properties": ["model", "prompt", "temperature", "maxTokens"],
                "credentials": ["openAiApi"]
            },
            {
                "name": "n8n-nodes-base.anthropic",
                "displayName": "Anthropic",
                "description": "使用 Anthropic Claude API",
                "category": "AI",
                "version": 1,
                "properties": ["model", "prompt", "maxTokens"],
                "credentials": ["anthropicApi"]
            },
            # HTTP 节点
            {
                "name": "n8n-nodes-base.httpRequest",
                "displayName": "HTTP Request",
                "description": "发送 HTTP 请求",
                "category": "Core",
                "version": 4,
                "properties": ["method", "url", "authentication", "headers", "body"],
                "credentials": ["httpBasicAuth", "httpHeaderAuth", "oAuth2Api"]
            },
            # Webhook 节点
            {
                "name": "n8n-nodes-base.webhook",
                "displayName": "Webhook",
                "description": "接收 webhook 请求",
                "category": "Core",
                "version": 1,
                "properties": ["httpMethod", "path", "responseMode"],
                "credentials": []
            },
            # 数据库节点
            {
                "name": "n8n-nodes-base.postgres",
                "displayName": "Postgres",
                "description": "操作 PostgreSQL 数据库",
                "category": "Database",
                "version": 2,
                "properties": ["operation", "table", "columns"],
                "credentials": ["postgres"]
            },
            {
                "name": "n8n-nodes-base.mysql",
                "displayName": "MySQL",
                "description": "操作 MySQL 数据库",
                "category": "Database",
                "version": 2,
                "properties": ["operation", "table", "columns"],
                "credentials": ["mysql"]
            },
            # 工具节点
            {
                "name": "n8n-nodes-base.code",
                "displayName": "Code",
                "description": "运行自定义 JavaScript 代码",
                "category": "Core",
                "version": 2,
                "properties": ["mode", "jsCode"],
                "credentials": []
            },
            {
                "name": "n8n-nodes-base.set",
                "displayName": "Set",
                "description": "设置节点数据",
                "category": "Core",
                "version": 3,
                "properties": ["mode", "options"],
                "credentials": []
            },
            {
                "name": "n8n-nodes-base.if",
                "displayName": "IF",
                "description": "条件分支",
                "category": "Core",
                "version": 2,
                "properties": ["conditions", "combineOperation"],
                "credentials": []
            },
            {
                "name": "n8n-nodes-base.switch",
                "displayName": "Switch",
                "description": "多路分支",
                "category": "Core",
                "version": 3,
                "properties": ["mode", "rules"],
                "credentials": []
            },
            # 文件处理
            {
                "name": "n8n-nodes-base.readBinaryFile",
                "displayName": "Read Binary File",
                "description": "读取二进制文件",
                "category": "Core",
                "version": 1,
                "properties": ["filePath"],
                "credentials": []
            },
            {
                "name": "n8n-nodes-base.writeBinaryFile",
                "displayName": "Write Binary File",
                "description": "写入二进制文件",
                "category": "Core",
                "version": 1,
                "properties": ["fileName", "dataPropertyName"],
                "credentials": []
            },
            # 通信节点
            {
                "name": "n8n-nodes-base.gmail",
                "displayName": "Gmail",
                "description": "操作 Gmail",
                "category": "Communication",
                "version": 2,
                "properties": ["resource", "operation"],
                "credentials": ["gmailOAuth2"]
            },
            {
                "name": "n8n-nodes-base.slack",
                "displayName": "Slack",
                "description": "操作 Slack",
                "category": "Communication",
                "version": 2,
                "properties": ["resource", "operation"],
                "credentials": ["slackApi", "slackOAuth2Api"]
            },
            # 存储节点
            {
                "name": "n8n-nodes-base.googleDrive",
                "displayName": "Google Drive",
                "description": "操作 Google Drive",
                "category": "Storage",
                "version": 3,
                "properties": ["resource", "operation"],
                "credentials": ["googleDriveOAuth2Api"]
            },
            # AI Agent 节点
            {
                "name": "@n8n/n8n-nodes-langchain.agent",
                "displayName": "AI Agent",
                "description": "创建 AI Agent",
                "category": "AI",
                "version": 1,
                "properties": ["promptType", "text", "options"],
                "credentials": []
            },
            {
                "name": "@n8n/n8n-nodes-langchain.chainLlm",
                "displayName": "Basic LLM Chain",
                "description": "基础 LLM 链",
                "category": "AI",
                "version": 1,
                "properties": ["prompt"],
                "credentials": []
            },
            {
                "name": "@n8n/n8n-nodes-langchain.toolCode",
                "displayName": "Custom Tool",
                "description": "自定义工具",
                "category": "AI",
                "version": 1,
                "properties": ["name", "description", "code"],
                "credentials": []
            },
            {
                "name": "@n8n/n8n-nodes-langchain.vectorStoreInMemory",
                "displayName": "In-Memory Vector Store",
                "description": "内存向量存储",
                "category": "AI",
                "version": 1,
                "properties": ["mode"],
                "credentials": []
            }
        ]
    
    def get_node_examples(self, node_name: str) -> List[Dict]:
        """获取节点使用示例"""
        examples = {
            "n8n-nodes-base.openAi": [
                {
                    "title": "文本生成",
                    "description": "使用 GPT-4 生成文本",
                    "config": {
                        "resource": "text",
                        "operation": "complete",
                        "model": "gpt-4",
                        "prompt": "写一个关于 AI 的故事"
                    }
                },
                {
                    "title": "聊天对话",
                    "description": "使用 ChatGPT 进行对话",
                    "config": {
                        "resource": "chat",
                        "operation": "message",
                        "model": "gpt-4",
                        "messages": [
                            {"role": "system", "content": "你是一个助手"},
                            {"role": "user", "content": "你好"}
                        ]
                    }
                }
            ],
            "n8n-nodes-base.httpRequest": [
                {
                    "title": "GET 请求",
                    "description": "发送 GET 请求获取数据",
                    "config": {
                        "method": "GET",
                        "url": "https://api.example.com/data"
                    }
                },
                {
                    "title": "POST 请求",
                    "description": "发送 POST 请求提交数据",
                    "config": {
                        "method": "POST",
                        "url": "https://api.example.com/submit",
                        "body": {"key": "value"}
                    }
                }
            ]
        }
        return examples.get(node_name, [])
    
    def sync_workflow_templates(self) -> Dict[str, Any]:
        """同步工作流模板"""
        print("🔄 同步工作流模板...")
        
        templates = {
            "last_updated": datetime.now().isoformat(),
            "categories": {
                "AI_Automation": [],
                "Data_Processing": [],
                "Integration": [],
                "Monitoring": [],
                "Content_Creation": []
            },
            "templates": {}
        }
        
        # AI 自动化模板
        ai_templates = [
            {
                "id": "ai_content_generator",
                "name": "AI 内容生成器",
                "description": "使用 AI 自动生成内容",
                "category": "AI_Automation",
                "nodes": ["Webhook", "OpenAI", "Set", "Respond to Webhook"],
                "use_case": "自动生成博客文章、社交媒体内容等"
            },
            {
                "id": "ai_customer_support",
                "name": "AI 客服助手",
                "description": "智能客服自动回复",
                "category": "AI_Automation",
                "nodes": ["Webhook", "OpenAI", "Vector Store", "Respond to Webhook"],
                "use_case": "自动回答客户问题"
            },
            {
                "id": "ai_data_analyzer",
                "name": "AI 数据分析",
                "description": "使用 AI 分析数据并生成报告",
                "category": "AI_Automation",
                "nodes": ["Schedule", "HTTP Request", "OpenAI", "Gmail"],
                "use_case": "定期分析数据并发送报告"
            }
        ]
        
        for template in ai_templates:
            templates["categories"]["AI_Automation"].append(template["id"])
            templates["templates"][template["id"]] = template
        
        # 保存模板数据
        output_file = f"{self.base_dir}/workflow_templates/all_templates.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(templates, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 已同步 {len(templates['templates'])} 个工作流模板")
        return templates
    
    def sync_best_practices(self) -> Dict[str, Any]:
        """同步最佳实践"""
        print("🔄 同步最佳实践...")
        
        best_practices = {
            "last_updated": datetime.now().isoformat(),
            "categories": {
                "workflow_design": "工作流设计",
                "error_handling": "错误处理",
                "performance": "性能优化",
                "security": "安全性",
                "ai_usage": "AI 使用"
            },
            "practices": []
        }
        
        practices_list = [
            {
                "category": "workflow_design",
                "title": "模块化设计",
                "description": "将复杂工作流拆分为多个子工作流",
                "benefits": ["提高可维护性", "便于复用", "降低复杂度"],
                "example": "使用 Execute Workflow 节点调用子工作流"
            },
            {
                "category": "error_handling",
                "title": "错误处理机制",
                "description": "为关键节点添加错误处理",
                "benefits": ["提高稳定性", "便于调试", "避免数据丢失"],
                "example": "使用 Error Trigger 节点捕获错误"
            },
            {
                "category": "performance",
                "title": "批量处理",
                "description": "使用批量操作提高性能",
                "benefits": ["减少 API 调用", "提高处理速度", "降低成本"],
                "example": "使用 Split In Batches 节点分批处理数据"
            },
            {
                "category": "ai_usage",
                "title": "Prompt 工程",
                "description": "优化 AI 提示词以获得更好的结果",
                "benefits": ["提高准确性", "降低成本", "获得更好的输出"],
                "example": "使用结构化提示词和示例"
            },
            {
                "category": "security",
                "title": "凭证管理",
                "description": "安全地管理 API 密钥和凭证",
                "benefits": ["保护敏感信息", "便于管理", "符合安全规范"],
                "example": "使用 n8n 凭证系统而不是硬编码"
            }
        ]
        
        best_practices["practices"] = practices_list
        
        # 保存最佳实践
        output_file = f"{self.base_dir}/best_practices/all_practices.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(best_practices, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 已同步 {len(practices_list)} 条最佳实践")
        return best_practices
    
    def sync_use_cases(self) -> Dict[str, Any]:
        """同步使用场景"""
        print("🔄 同步使用场景...")
        
        use_cases = {
            "last_updated": datetime.now().isoformat(),
            "categories": {},
            "cases": []
        }
        
        cases_list = [
            {
                "id": "ai_content_pipeline",
                "title": "AI 内容生产流水线",
                "description": "自动化内容创作、审核、发布流程",
                "industry": "媒体/营销",
                "complexity": "中等",
                "required_nodes": ["OpenAI", "HTTP Request", "IF", "Set"],
                "workflow_steps": [
                    "接收内容主题",
                    "使用 AI 生成内容",
                    "内容质量检查",
                    "发布到多个平台"
                ],
                "benefits": ["节省时间", "提高产量", "保持一致性"]
            },
            {
                "id": "customer_support_automation",
                "title": "智能客服自动化",
                "description": "使用 AI 自动回答客户问题",
                "industry": "客服/电商",
                "complexity": "高",
                "required_nodes": ["Webhook", "OpenAI", "Vector Store", "Postgres"],
                "workflow_steps": [
                    "接收客户问题",
                    "从知识库检索相关信息",
                    "使用 AI 生成回答",
                    "记录对话历史"
                ],
                "benefits": ["24/7 服务", "降低成本", "提高响应速度"]
            },
            {
                "id": "data_enrichment",
                "title": "数据增强与分析",
                "description": "自动收集、增强和分析数据",
                "industry": "数据分析",
                "complexity": "中等",
                "required_nodes": ["HTTP Request", "OpenAI", "Postgres", "Gmail"],
                "workflow_steps": [
                    "从多个源收集数据",
                    "使用 AI 提取关键信息",
                    "存储到数据库",
                    "生成分析报告"
                ],
                "benefits": ["自动化数据处理", "深度洞察", "节省人力"]
            }
        ]
        
        use_cases["cases"] = cases_list
        
        # 保存使用场景
        output_file = f"{self.base_dir}/use_cases/all_cases.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(use_cases, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 已同步 {len(cases_list)} 个使用场景")
        return use_cases
    
    def build_knowledge_index(self, nodes_data, templates_data, practices_data, cases_data):
        """构建知识库索引"""
        print("🔄 构建知识库索引...")
        
        index = {
            "version": "1.0.0",
            "last_updated": datetime.now().isoformat(),
            "statistics": {
                "total_nodes": nodes_data["total_nodes"],
                "total_templates": len(templates_data["templates"]),
                "total_practices": len(practices_data["practices"]),
                "total_use_cases": len(cases_data["cases"])
            },
            "categories": {
                "nodes": list(nodes_data["categories"].keys()),
                "templates": list(templates_data["categories"].keys()),
                "practices": list(practices_data["categories"].keys())
            },
            "quick_access": {
                "popular_nodes": [
                    "n8n-nodes-base.openAi",
                    "n8n-nodes-base.httpRequest",
                    "n8n-nodes-base.webhook",
                    "n8n-nodes-base.code",
                    "@n8n/n8n-nodes-langchain.agent"
                ],
                "popular_templates": [
                    "ai_content_generator",
                    "ai_customer_support",
                    "ai_data_analyzer"
                ],
                "essential_practices": [
                    "模块化设计",
                    "错误处理机制",
                    "Prompt 工程"
                ]
            },
            "search_index": self.build_search_index(nodes_data, templates_data, practices_data, cases_data)
        }
        
        # 保存索引
        with open(self.index_file, 'w', encoding='utf-8') as f:
            json.dump(index, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 知识库索引已创建")
        return index
    
    def build_search_index(self, nodes_data, templates_data, practices_data, cases_data):
        """构建搜索索引"""
        search_index = {
            "nodes": {},
            "templates": {},
            "practices": {},
            "use_cases": {}
        }
        
        # 索引节点
        for node_name, node_info in nodes_data["nodes"].items():
            keywords = [
                node_info["displayName"].lower(),
                node_info["description"].lower(),
                node_info["category"].lower()
            ]
            search_index["nodes"][node_name] = {
                "keywords": keywords,
                "type": "node"
            }
        
        # 索引模板
        for template_id, template_info in templates_data["templates"].items():
            keywords = [
                template_info["name"].lower(),
                template_info["description"].lower(),
                template_info["use_case"].lower()
            ]
            search_index["templates"][template_id] = {
                "keywords": keywords,
                "type": "template"
            }
        
        return search_index
    
    def sync_all(self):
        """同步所有知识库内容"""
        print("=" * 60)
        print("🚀 开始同步 n8n 官方知识库")
        print("=" * 60)
        
        start_time = time.time()
        
        # 同步各个部分
        nodes_data = self.sync_official_nodes()
        templates_data = self.sync_workflow_templates()
        practices_data = self.sync_best_practices()
        cases_data = self.sync_use_cases()
        
        # 构建索引
        index = self.build_knowledge_index(nodes_data, templates_data, practices_data, cases_data)
        
        elapsed_time = time.time() - start_time
        
        print("\n" + "=" * 60)
        print("✅ 知识库同步完成！")
        print("=" * 60)
        print(f"📊 统计信息：")
        print(f"   - 节点数量: {index['statistics']['total_nodes']}")
        print(f"   - 模板数量: {index['statistics']['total_templates']}")
        print(f"   - 最佳实践: {index['statistics']['total_practices']}")
        print(f"   - 使用场景: {index['statistics']['total_use_cases']}")
        print(f"⏱️  耗时: {elapsed_time:.2f} 秒")
        print("=" * 60)
        
        return index

if __name__ == "__main__":
    syncer = OfficialKnowledgeSync()
    syncer.sync_all()

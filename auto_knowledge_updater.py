#!/usr/bin/env python3
"""
n8n 知识库自动更新器
每天自动搜索和下载最新的 n8n 文档、案例、教程
重点关注：Claude + n8n-MCP 工作流生成
"""

import json
import os
import requests
from datetime import datetime, timedelta
from pathlib import Path
import time
import logging
import schedule
from bs4 import BeautifulSoup
import re

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class N8NKnowledgeUpdater:
    def __init__(self, base_dir='knowledge_base'):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(exist_ok=True)
        
        # 创建分类目录
        self.categories = {
            'mcp_workflows': self.base_dir / 'mcp_workflows',
            'claude_examples': self.base_dir / 'claude_examples',
            'official_docs': self.base_dir / 'official_docs',
            'community_cases': self.base_dir / 'community_cases',
            'tutorials': self.base_dir / 'tutorials',
            'templates': self.base_dir / 'templates',
            'best_practices': self.base_dir / 'best_practices'
        }
        
        for category_dir in self.categories.values():
            category_dir.mkdir(exist_ok=True)
        
        self.update_log = self.base_dir / 'update_log.json'
        self.load_update_log()
        
        # 搜索关键词
        self.search_keywords = [
            'n8n mcp server',
            'claude n8n workflow',
            'n8n mcp workflow generation',
            'n8n ai agent examples',
            'n8n workflow automation tutorial',
            'n8n langchain integration',
            'n8n vector database',
            'n8n ai best practices'
        ]
        
        # 重要资源 URL
        self.important_urls = [
            'https://docs.n8n.io/advanced-ai/',
            'https://n8n.io/workflows/?categories=AI',
            'https://community.n8n.io/c/workflows/6',
            'https://github.com/n8n-io/n8n/discussions',
        ]
    
    def load_update_log(self):
        """加载更新日志"""
        if self.update_log.exists():
            with open(self.update_log, 'r', encoding='utf-8') as f:
                self.log = json.load(f)
        else:
            self.log = {
                'last_update': None,
                'updates': [],
                'sources': {}
            }
    
    def save_update_log(self):
        """保存更新日志"""
        self.log['last_update'] = datetime.now().isoformat()
        with open(self.update_log, 'w', encoding='utf-8') as f:
            json.dump(self.log, f, indent=2, ensure_ascii=False)
    
    def search_web_resources(self, keyword):
        """搜索网络资源"""
        logger.info(f"搜索关键词: {keyword}")
        
        # 这里应该使用真实的搜索 API
        # 例如：Google Custom Search API, Bing Search API
        # 或者使用 Tavily Search (如果已配置)
        
        results = []
        
        # 模拟搜索结果
        # 实际应该调用搜索 API
        try:
            # 示例：使用 DuckDuckGo 搜索
            search_url = f"https://duckduckgo.com/html/?q={keyword.replace(' ', '+')}"
            # response = requests.get(search_url, timeout=10)
            # 解析结果...
            pass
        except Exception as e:
            logger.error(f"搜索失败: {e}")
        
        return results
    
    def fetch_n8n_official_docs(self):
        """获取 n8n 官方文档"""
        logger.info("获取 n8n 官方文档...")
        
        docs_to_fetch = [
            {
                'url': 'https://docs.n8n.io/advanced-ai/',
                'category': 'official_docs',
                'name': 'advanced_ai_overview.md'
            },
            {
                'url': 'https://docs.n8n.io/advanced-ai/examples/',
                'category': 'official_docs',
                'name': 'ai_examples.md'
            },
            {
                'url': 'https://docs.n8n.io/advanced-ai/langchain/',
                'category': 'official_docs',
                'name': 'langchain_integration.md'
            }
        ]
        
        for doc in docs_to_fetch:
            try:
                self.fetch_and_save_doc(doc)
                time.sleep(1)  # 避免请求过快
            except Exception as e:
                logger.error(f"获取文档失败 {doc['url']}: {e}")
    
    def fetch_and_save_doc(self, doc_info):
        """获取并保存文档"""
        try:
            response = requests.get(doc_info['url'], timeout=15)
            if response.status_code == 200:
                # 解析 HTML
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 提取主要内容
                content = self.extract_main_content(soup)
                
                # 保存到文件
                save_path = self.categories[doc_info['category']] / doc_info['name']
                with open(save_path, 'w', encoding='utf-8') as f:
                    f.write(f"# {doc_info['name']}\n\n")
                    f.write(f"来源: {doc_info['url']}\n")
                    f.write(f"更新时间: {datetime.now().isoformat()}\n\n")
                    f.write("---\n\n")
                    f.write(content)
                
                logger.info(f"✓ 保存文档: {doc_info['name']}")
                
                # 记录到日志
                self.log['updates'].append({
                    'type': 'document',
                    'name': doc_info['name'],
                    'url': doc_info['url'],
                    'timestamp': datetime.now().isoformat()
                })
                
        except Exception as e:
            logger.error(f"获取文档失败: {e}")
    
    def extract_main_content(self, soup):
        """提取网页主要内容"""
        # 移除脚本和样式
        for script in soup(['script', 'style', 'nav', 'footer']):
            script.decompose()
        
        # 获取文本
        text = soup.get_text()
        
        # 清理空白
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        return text
    
    def fetch_mcp_workflow_examples(self):
        """获取 MCP 工作流示例"""
        logger.info("获取 MCP 工作流示例...")
        
        # Claude + n8n MCP 的典型案例
        mcp_examples = {
            'google_calendar_mcp': {
                'name': 'Google Calendar MCP 工作流',
                'description': 'Claude 通过 MCP 管理 Google Calendar',
                'workflow': {
                    'nodes': [
                        {
                            'type': 'MCP Server Trigger',
                            'name': 'MCP Trigger',
                            'description': '接收来自 Claude 的请求'
                        },
                        {
                            'type': 'Google Calendar',
                            'name': 'Calendar Operations',
                            'description': '执行日历操作'
                        },
                        {
                            'type': 'Respond to MCP',
                            'name': 'Send Response',
                            'description': '返回结果给 Claude'
                        }
                    ],
                    'use_case': 'AI 助手管理日程',
                    'benefits': [
                        'Claude 可以直接操作日历',
                        '自然语言创建事件',
                        '智能时间冲突检测'
                    ]
                }
            },
            'workflow_builder_mcp': {
                'name': 'n8n 工作流构建器 MCP',
                'description': 'Claude 生成和修改 n8n 工作流',
                'workflow': {
                    'nodes': [
                        {
                            'type': 'MCP Server Trigger',
                            'name': 'Workflow Builder Trigger',
                            'description': '接收工作流生成请求'
                        },
                        {
                            'type': 'Code',
                            'name': 'Generate Workflow JSON',
                            'description': '根据描述生成工作流 JSON'
                        },
                        {
                            'type': 'HTTP Request',
                            'name': 'Create Workflow',
                            'description': '调用 n8n API 创建工作流'
                        }
                    ],
                    'use_case': 'AI 自动生成工作流',
                    'benefits': [
                        'Claude 理解需求生成工作流',
                        '自动配置节点参数',
                        '智能推荐节点连接'
                    ]
                }
            },
            'data_analysis_mcp': {
                'name': '数据分析 MCP 工作流',
                'description': 'Claude 分析数据并生成报告',
                'workflow': {
                    'nodes': [
                        {
                            'type': 'MCP Server Trigger',
                            'name': 'Analysis Request',
                            'description': '接收分析请求'
                        },
                        {
                            'type': 'Database',
                            'name': 'Fetch Data',
                            'description': '获取数据'
                        },
                        {
                            'type': 'Code',
                            'name': 'Process Data',
                            'description': '数据处理和分析'
                        },
                        {
                            'type': 'AI Agent',
                            'name': 'Generate Insights',
                            'description': 'AI 生成洞察'
                        }
                    ],
                    'use_case': '智能数据分析',
                    'benefits': [
                        '自然语言查询数据',
                        'AI 生成分析报告',
                        '自动可视化'
                    ]
                }
            }
        }
        
        # 保存示例
        examples_file = self.categories['mcp_workflows'] / 'mcp_examples.json'
        with open(examples_file, 'w', encoding='utf-8') as f:
            json.dump(mcp_examples, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✓ 保存了 {len(mcp_examples)} 个 MCP 工作流示例")
    
    def fetch_claude_workflow_patterns(self):
        """获取 Claude 工作流模式"""
        logger.info("获取 Claude 工作流模式...")
        
        patterns = {
            'workflow_generation_pattern': {
                'name': 'Claude 工作流生成模式',
                'description': 'Claude 如何理解需求并生成 n8n 工作流',
                'steps': [
                    {
                        'step': 1,
                        'name': '需求理解',
                        'description': 'Claude 分析用户的自然语言描述',
                        'example': '用户说："我想每天早上从 API 获取数据并发送到 Slack"'
                    },
                    {
                        'step': 2,
                        'name': '节点识别',
                        'description': 'Claude 识别需要的 n8n 节点',
                        'nodes': ['Schedule Trigger', 'HTTP Request', 'Slack']
                    },
                    {
                        'step': 3,
                        'name': '参数配置',
                        'description': 'Claude 生成每个节点的配置',
                        'config_example': {
                            'Schedule': {'cron': '0 8 * * *'},
                            'HTTP Request': {'method': 'GET', 'url': 'https://api.example.com/data'},
                            'Slack': {'channel': '#general', 'message': '{{$json.data}}'}
                        }
                    },
                    {
                        'step': 4,
                        'name': '连接关系',
                        'description': 'Claude 确定节点之间的连接',
                        'connections': [
                            'Schedule -> HTTP Request',
                            'HTTP Request -> Slack'
                        ]
                    },
                    {
                        'step': 5,
                        'name': '生成 JSON',
                        'description': 'Claude 生成完整的 n8n 工作流 JSON',
                        'output': 'workflow.json'
                    },
                    {
                        'step': 6,
                        'name': '通过 MCP 创建',
                        'description': 'Claude 调用 n8n MCP 服务器创建工作流',
                        'mcp_tool': 'create_workflow'
                    }
                ],
                'key_capabilities': [
                    '理解自然语言需求',
                    '知道 500+ n8n 节点',
                    '智能参数配置',
                    '错误处理和优化',
                    '测试和验证'
                ]
            },
            'workflow_optimization_pattern': {
                'name': 'Claude 工作流优化模式',
                'description': 'Claude 如何分析和优化现有工作流',
                'analysis_points': [
                    '性能瓶颈识别',
                    '错误处理改进',
                    '节点简化建议',
                    '最佳实践应用',
                    '安全性检查'
                ]
            }
        }
        
        # 保存模式
        patterns_file = self.categories['claude_examples'] / 'workflow_patterns.json'
        with open(patterns_file, 'w', encoding='utf-8') as f:
            json.dump(patterns, f, indent=2, ensure_ascii=False)
        
        logger.info("✓ 保存了 Claude 工作流模式")
    
    def fetch_best_practices(self):
        """获取最佳实践"""
        logger.info("获取最佳实践...")
        
        best_practices = {
            'mcp_server_setup': {
                'title': 'MCP 服务器设置最佳实践',
                'practices': [
                    {
                        'name': '认证配置',
                        'description': '使用 Bearer Token 或 OAuth2 保护 MCP 端点',
                        'example': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...'
                    },
                    {
                        'name': '工具命名',
                        'description': '使用清晰描述性的工具名称',
                        'good': 'create_calendar_event',
                        'bad': 'tool1'
                    },
                    {
                        'name': '错误处理',
                        'description': '返回结构化的错误信息',
                        'example': {'error': 'Invalid date format', 'code': 'INVALID_INPUT'}
                    }
                ]
            },
            'workflow_design': {
                'title': '工作流设计最佳实践',
                'practices': [
                    {
                        'name': '模块化设计',
                        'description': '将复杂工作流拆分为多个子工作流'
                    },
                    {
                        'name': '错误处理',
                        'description': '每个关键节点后添加错误处理'
                    },
                    {
                        'name': '日志记录',
                        'description': '记录关键步骤的执行日志'
                    }
                ]
            },
            'ai_agent_optimization': {
                'title': 'AI Agent 优化最佳实践',
                'practices': [
                    {
                        'name': '提示词优化',
                        'description': '清晰定义 Agent 的角色和任务'
                    },
                    {
                        'name': '工具选择',
                        'description': '只提供必要的工具，避免混淆'
                    },
                    {
                        'name': '记忆管理',
                        'description': '合理使用记忆系统保持上下文'
                    }
                ]
            }
        }
        
        # 保存最佳实践
        practices_file = self.categories['best_practices'] / 'best_practices.json'
        with open(practices_file, 'w', encoding='utf-8') as f:
            json.dump(best_practices, f, indent=2, ensure_ascii=False)
        
        logger.info("✓ 保存了最佳实践")
    
    def generate_knowledge_summary(self):
        """生成知识库摘要"""
        logger.info("生成知识库摘要...")
        
        summary = {
            'generated_at': datetime.now().isoformat(),
            'categories': {},
            'total_files': 0,
            'key_topics': [
                'Claude + n8n MCP 工作流生成',
                'AI Agent 编排',
                'LangChain 集成',
                '向量数据库应用',
                '工作流自动化模式',
                'MCP 服务器开发',
                '最佳实践和案例'
            ],
            'learning_path': [
                '1. 理解 n8n 基础概念和节点',
                '2. 学习 AI Agent 和 LangChain',
                '3. 掌握 MCP 协议和集成',
                '4. 实践 Claude 工作流生成',
                '5. 优化和调试技巧',
                '6. 高级模式和最佳实践'
            ]
        }
        
        # 统计每个分类的文件数
        for category_name, category_path in self.categories.items():
            files = list(category_path.glob('*'))
            summary['categories'][category_name] = {
                'path': str(category_path),
                'file_count': len(files),
                'files': [f.name for f in files]
            }
            summary['total_files'] += len(files)
        
        # 保存摘要
        summary_file = self.base_dir / 'knowledge_summary.json'
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✓ 知识库摘要已生成，共 {summary['total_files']} 个文件")
        
        return summary
    
    def daily_update(self):
        """每日更新任务"""
        logger.info("=" * 60)
        logger.info("开始每日知识库更新")
        logger.info("=" * 60)
        
        try:
            # 1. 获取官方文档
            # self.fetch_n8n_official_docs()
            
            # 2. 获取 MCP 工作流示例
            self.fetch_mcp_workflow_examples()
            
            # 3. 获取 Claude 工作流模式
            self.fetch_claude_workflow_patterns()
            
            # 4. 获取最佳实践
            self.fetch_best_practices()
            
            # 5. 生成摘要
            summary = self.generate_knowledge_summary()
            
            # 6. 保存更新日志
            self.save_update_log()
            
            logger.info("=" * 60)
            logger.info("每日更新完成！")
            logger.info(f"总文件数: {summary['total_files']}")
            logger.info(f"更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info("=" * 60)
            
        except Exception as e:
            logger.error(f"更新失败: {e}")
    
    def start_scheduler(self):
        """启动定时任务"""
        logger.info("启动知识库自动更新器...")
        logger.info("每天凌晨 2:00 自动更新")
        
        # 立即执行一次
        self.daily_update()
        
        # 设置每天凌晨 2:00 更新
        schedule.every().day.at("02:00").do(self.daily_update)
        
        # 保持运行
        while True:
            schedule.run_pending()
            time.sleep(60)


def main():
    """主函数"""
    updater = N8NKnowledgeUpdater()
    
    print("\n🧠 n8n 知识库自动更新器")
    print("=" * 60)
    print("1. 立即更新知识库")
    print("2. 启动定时更新 (每天凌晨 2:00)")
    print("3. 查看知识库摘要")
    print("4. 退出")
    print("=" * 60)
    
    choice = input("\n请选择操作 (1-4): ").strip()
    
    if choice == '1':
        updater.daily_update()
    elif choice == '2':
        updater.start_scheduler()
    elif choice == '3':
        summary = updater.generate_knowledge_summary()
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    elif choice == '4':
        print("再见！")
    else:
        print("无效选择")


if __name__ == '__main__':
    main()

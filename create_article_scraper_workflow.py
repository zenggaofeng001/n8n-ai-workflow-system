"""
创建文章抓取工作流
结合 Docker 网络搜索、HTML 提取、AI 处理等节点
"""

import requests
import json
from datetime import datetime

class ArticleScraperWorkflow:
    def __init__(self):
        self.n8n_url = "http://localhost:5679"
        self.api_url = f"{self.n8n_url}/api/v1"
        self.api_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MDAzNDI2fQ.E9ob5aI9mXiVm8W54wUAxLaJMqqkDc2Po0fv08tiU04"
        
        self.headers = {
            'Content-Type': 'application/json',
            'X-N8N-API-KEY': self.api_key
        }
    
    def create_workflow(self):
        """创建文章抓取工作流"""
        print("="*60)
        print("创建文章抓取工作流")
        print("="*60)
        
        workflow = {
            "name": f"文章抓取器 - {datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "nodes": [
                # 1. Webhook 触发器 - 接收文章 URL
                {
                    "parameters": {
                        "httpMethod": "POST",
                        "path": "scrape-article",
                        "responseMode": "responseNode",
                        "options": {}
                    },
                    "id": "webhook_trigger",
                    "name": "接收文章URL",
                    "type": "n8n-nodes-base.webhook",
                    "typeVersion": 1.1,
                    "position": [240, 300],
                    "webhookId": "scrape-article"
                },
                
                # 2. HTTP Request - 获取文章页面
                {
                    "parameters": {
                        "method": "GET",
                        "url": "={{ $json.url }}",
                        "options": {
                            "timeout": 30000,
                            "redirect": {
                                "redirect": {
                                    "followRedirects": True,
                                    "maxRedirects": 5
                                }
                            }
                        }
                    },
                    "id": "http_request",
                    "name": "获取网页内容",
                    "type": "n8n-nodes-base.httpRequest",
                    "typeVersion": 4.2,
                    "position": [460, 300]
                },
                
                # 3. HTML Extract - 提取文章内容
                {
                    "parameters": {
                        "operation": "extractHtmlContent",
                        "dataPropertyName": "data",
                        "extractionValues": {
                            "values": [
                                {
                                    "key": "title",
                                    "cssSelector": "h1, .title, .article-title, [class*='title']",
                                    "returnValue": "text"
                                },
                                {
                                    "key": "content",
                                    "cssSelector": "article, .content, .article-content, [class*='content'], main",
                                    "returnValue": "html"
                                },
                                {
                                    "key": "author",
                                    "cssSelector": ".author, [class*='author'], [rel='author']",
                                    "returnValue": "text"
                                },
                                {
                                    "key": "date",
                                    "cssSelector": "time, .date, [class*='date'], [datetime]",
                                    "returnValue": "text"
                                }
                            ]
                        }
                    },
                    "id": "html_extract",
                    "name": "提取文章信息",
                    "type": "n8n-nodes-base.html",
                    "typeVersion": 1.2,
                    "position": [680, 300]
                },
                
                # 4. Code - 清理和格式化数据
                {
                    "parameters": {
                        "jsCode": """// 清理 HTML 标签
function cleanHtml(html) {
    if (!html) return '';
    
    // 移除 script 和 style 标签
    html = html.replace(/<script[^>]*>.*?<\\/script>/gi, '');
    html = html.replace(/<style[^>]*>.*?<\\/style>/gi, '');
    
    // 移除 HTML 标签
    html = html.replace(/<[^>]+>/g, ' ');
    
    // 清理多余空白
    html = html.replace(/\\s+/g, ' ').trim();
    
    return html;
}

// 处理数据
const item = $input.first().json;

return {
    url: $('接收文章URL').first().json.url,
    title: item.title || '未找到标题',
    content: cleanHtml(item.content),
    author: item.author || '未知作者',
    date: item.date || new Date().toISOString(),
    word_count: cleanHtml(item.content).length,
    scraped_at: new Date().toISOString()
};"""
                    },
                    "id": "code_clean",
                    "name": "清理数据",
                    "type": "n8n-nodes-base.code",
                    "typeVersion": 2,
                    "position": [900, 300]
                },
                
                # 5. OpenAI - AI 总结文章
                {
                    "parameters": {
                        "resource": "text",
                        "operation": "message",
                        "model": "gpt-4",
                        "messages": {
                            "values": [
                                {
                                    "role": "system",
                                    "content": "你是一个专业的文章分析助手。请总结文章的核心内容，提取关键信息。"
                                },
                                {
                                    "role": "user",
                                    "content": "=请总结以下文章：\\n\\n标题：{{ $json.title }}\\n\\n内容：{{ $json.content.substring(0, 3000) }}\\n\\n请提供：\\n1. 核心观点（3-5个要点）\\n2. 关键信息\\n3. 文章类型\\n4. 目标读者"
                                }
                            ]
                        },
                        "options": {
                            "temperature": 0.3,
                            "maxTokens": 1000
                        }
                    },
                    "id": "openai_summary",
                    "name": "AI总结",
                    "type": "n8n-nodes-base.openAi",
                    "typeVersion": 1.3,
                    "position": [1120, 300]
                },
                
                # 6. Set - 组合最终结果
                {
                    "parameters": {
                        "mode": "manual",
                        "duplicateItem": False,
                        "assignments": {
                            "assignments": [
                                {
                                    "id": "result_url",
                                    "name": "url",
                                    "value": "={{ $('清理数据').item.json.url }}",
                                    "type": "string"
                                },
                                {
                                    "id": "result_title",
                                    "name": "title",
                                    "value": "={{ $('清理数据').item.json.title }}",
                                    "type": "string"
                                },
                                {
                                    "id": "result_author",
                                    "name": "author",
                                    "value": "={{ $('清理数据').item.json.author }}",
                                    "type": "string"
                                },
                                {
                                    "id": "result_date",
                                    "name": "date",
                                    "value": "={{ $('清理数据').item.json.date }}",
                                    "type": "string"
                                },
                                {
                                    "id": "result_content",
                                    "name": "content",
                                    "value": "={{ $('清理数据').item.json.content }}",
                                    "type": "string"
                                },
                                {
                                    "id": "result_word_count",
                                    "name": "word_count",
                                    "value": "={{ $('清理数据').item.json.word_count }}",
                                    "type": "number"
                                },
                                {
                                    "id": "result_summary",
                                    "name": "ai_summary",
                                    "value": "={{ $json.message.content }}",
                                    "type": "string"
                                },
                                {
                                    "id": "result_scraped_at",
                                    "name": "scraped_at",
                                    "value": "={{ $('清理数据').item.json.scraped_at }}",
                                    "type": "string"
                                }
                            ]
                        }
                    },
                    "id": "set_result",
                    "name": "组合结果",
                    "type": "n8n-nodes-base.set",
                    "typeVersion": 3.3,
                    "position": [1340, 300]
                },
                
                # 7. Respond to Webhook - 返回结果
                {
                    "parameters": {
                        "respondWith": "json",
                        "responseBody": "={{ $json }}"
                    },
                    "id": "respond",
                    "name": "返回结果",
                    "type": "n8n-nodes-base.respondToWebhook",
                    "typeVersion": 1,
                    "position": [1560, 300]
                }
            ],
            
            "connections": {
                "接收文章URL": {
                    "main": [[{"node": "获取网页内容", "type": "main", "index": 0}]]
                },
                "获取网页内容": {
                    "main": [[{"node": "提取文章信息", "type": "main", "index": 0}]]
                },
                "提取文章信息": {
                    "main": [[{"node": "清理数据", "type": "main", "index": 0}]]
                },
                "清理数据": {
                    "main": [[{"node": "AI总结", "type": "main", "index": 0}]]
                },
                "AI总结": {
                    "main": [[{"node": "组合结果", "type": "main", "index": 0}]]
                },
                "组合结果": {
                    "main": [[{"node": "返回结果", "type": "main", "index": 0}]]
                }
            },
            
            "settings": {
                "executionOrder": "v1"
            }
        }
        
        print(f"\n工作流结构:")
        print(f"  节点数: {len(workflow['nodes'])}")
        print(f"  连接数: {len(workflow['connections'])}")
        
        print(f"\n节点列表:")
        for i, node in enumerate(workflow['nodes'], 1):
            print(f"  {i}. {node['name']} ({node['type']})")
        
        # 创建工作流
        try:
            response = requests.post(
                f"{self.api_url}/workflows",
                headers=self.headers,
                json=workflow,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                created = response.json()
                workflow_id = created.get('id')
                
                print(f"\n✅ 工作流创建成功!")
                print(f"  ID: {workflow_id}")
                print(f"  名称: {created.get('name')}")
                print(f"  URL: {self.n8n_url}/workflow/{workflow_id}")
                
                # 获取 Webhook URL
                webhook_url = f"{self.n8n_url}/webhook/scrape-article"
                print(f"\n📡 Webhook URL:")
                print(f"  {webhook_url}")
                
                print(f"\n🧪 测试命令:")
                print(f'  curl -X POST {webhook_url} \\')
                print(f'    -H "Content-Type: application/json" \\')
                print(f'    -d \'{{"url": "https://example.com/article"}}\'')
                
                return workflow_id, webhook_url
            else:
                print(f"\n❌ 创建失败: {response.status_code}")
                print(f"  响应: {response.text}")
                return None, None
                
        except Exception as e:
            print(f"\n❌ 创建失败: {e}")
            return None, None
    
    def test_workflow(self, webhook_url):
        """测试工作流"""
        print("\n" + "="*60)
        print("测试工作流")
        print("="*60)
        
        # 测试 URL（使用一个公开的文章）
        test_url = "https://docs.n8n.io/workflows/components/"
        
        print(f"\n测试 URL: {test_url}")
        print(f"发送请求到: {webhook_url}")
        
        try:
            response = requests.post(
                webhook_url,
                json={"url": test_url},
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                
                print(f"\n✅ 测试成功!")
                print(f"\n提取的信息:")
                print(f"  标题: {result.get('title', 'N/A')[:80]}")
                print(f"  作者: {result.get('author', 'N/A')}")
                print(f"  日期: {result.get('date', 'N/A')}")
                print(f"  字数: {result.get('word_count', 0)}")
                
                if 'ai_summary' in result:
                    print(f"\n  AI 总结:")
                    summary = result['ai_summary'][:200]
                    print(f"  {summary}...")
                
                print(f"\n完整结果已保存到: test_result.json")
                with open('test_result.json', 'w', encoding='utf-8') as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)
                
                return True
            else:
                print(f"\n❌ 测试失败: {response.status_code}")
                print(f"  响应: {response.text[:200]}")
                return False
                
        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            return False
    
    def run(self):
        """运行完整流程"""
        print("="*60)
        print("文章抓取工作流创建器")
        print("="*60)
        print(f"\n时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # 创建工作流
        workflow_id, webhook_url = self.create_workflow()
        
        if not workflow_id:
            print("\n❌ 工作流创建失败")
            return False
        
        # 询问是否测试
        print("\n" + "="*60)
        test = input("是否测试工作流? (y/n): ").strip().lower()
        
        if test == 'y':
            success = self.test_workflow(webhook_url)
            
            if success:
                print("\n" + "="*60)
                print("✅ 所有操作完成!")
                print("="*60)
                print(f"\n工作流已就绪，可以开始使用:")
                print(f"  1. 在 n8n 中打开: {self.n8n_url}/workflow/{workflow_id}")
                print(f"  2. 使用 Webhook: {webhook_url}")
                print(f"  3. 发送 POST 请求，包含 {{'url': '文章URL'}}")
                print("\n")
                return True
        
        return True


if __name__ == "__main__":
    creator = ArticleScraperWorkflow()
    creator.run()

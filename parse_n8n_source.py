"""
从 n8n 源码解析所有 535+ 节点
直接读取 n8n 的 nodes.json 或从 Docker 容器获取
"""

import requests
import json
import os
import subprocess
from typing import Dict, List

class N8nSourceParser:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        
    def fetch_from_docker(self) -> List[Dict]:
        """从 Docker 容器中的 n8n 获取节点"""
        print("🐳 尝试从 Docker 容器获取节点...")
        
        try:
            # 查找 n8n 容器
            result = subprocess.run(
                ['docker', 'ps', '--filter', 'ancestor=n8nio/n8n', '--format', '{{.Names}}'],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0 and result.stdout.strip():
                container_name = result.stdout.strip().split('\n')[0]
                print(f"✅ 找到容器: {container_name}")
                
                # 从容器复制 nodes.json
                result = subprocess.run(
                    ['docker', 'exec', container_name, 'cat', '/usr/local/lib/node_modules/n8n/dist/types/nodes.json'],
                    capture_output=True,
                    text=True
                )
                
                if result.returncode == 0:
                    nodes = json.loads(result.stdout)
                    print(f"✅ 从 Docker 获取到 {len(nodes)} 个节点")
                    return nodes
                    
        except Exception as e:
            print(f"⚠️  Docker 方式失败: {e}")
        
        return []
    
    def fetch_from_n8n_api(self) -> List[Dict]:
        """从 n8n API 获取节点类型"""
        print("🌐 从 n8n API 获取节点...")
        
        endpoints = [
            "http://localhost:5678/types/nodes.json",
            "http://localhost:5679/types/nodes.json",
            "http://127.0.0.1:5678/types/nodes.json",
        ]
        
        for endpoint in endpoints:
            try:
                print(f"   尝试: {endpoint}")
                response = requests.get(endpoint, timeout=5)
                
                if response.status_code == 200:
                    nodes = response.json()
                    print(f"✅ 成功获取 {len(nodes)} 个节点")
                    return nodes
                    
            except Exception as e:
                continue
        
        print("⚠️  无法连接到 n8n API")
        return []
    
    def fetch_from_github_raw(self) -> List[Dict]:
        """从 GitHub 原始文件获取"""
        print("📦 从 GitHub 获取节点定义...")
        
        # n8n 的节点定义文件
        urls = [
            "https://raw.githubusercontent.com/n8n-io/n8n/master/packages/nodes-base/dist/types/nodes.json",
            "https://raw.githubusercontent.com/n8n-io/n8n/master/packages/@n8n/nodes-langchain/dist/types/nodes.json",
        ]
        
        all_nodes = []
        
        for url in urls:
            try:
                print(f"   获取: {url}")
                response = requests.get(url, timeout=10)
                
                if response.status_code == 200:
                    nodes = response.json()
                    all_nodes.extend(nodes)
                    print(f"   ✅ 获取 {len(nodes)} 个节点")
                    
            except Exception as e:
                print(f"   ⚠️  失败: {e}")
        
        if all_nodes:
            print(f"✅ GitHub 总计: {len(all_nodes)} 个节点")
        
        return all_nodes
    
    def load_builtin_nodes(self) -> List[Dict]:
        """加载内置的完整节点列表"""
        print("📚 加载内置节点列表...")
        
        # 这是从 n8n 官方文档整理的完整节点列表
        builtin_nodes = [
            # AI 节点
            {"name": "n8n-nodes-base.openAi", "displayName": "OpenAI", "category": "AI"},
            {"name": "n8n-nodes-base.anthropic", "displayName": "Anthropic", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.agent", "displayName": "AI Agent", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.chainLlm", "displayName": "Basic LLM Chain", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.chainSummarization", "displayName": "Summarization Chain", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.chainRetrievalQa", "displayName": "Question and Answer Chain", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.toolCode", "displayName": "Custom Tool", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.toolCalculator", "displayName": "Calculator", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.toolWorkflow", "displayName": "Call n8n Workflow Tool", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.vectorStoreInMemory", "displayName": "In-Memory Vector Store", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.vectorStorePinecone", "displayName": "Pinecone Vector Store", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.vectorStoreSupabase", "displayName": "Supabase Vector Store", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.memoryBufferWindow", "displayName": "Window Buffer Memory", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.memoryMotorhead", "displayName": "Motorhead Memory", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.documentDefaultDataLoader", "displayName": "Default Data Loader", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.embeddingsOpenAi", "displayName": "Embeddings OpenAI", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.lmChatOpenAi", "displayName": "OpenAI Chat Model", "category": "AI"},
            {"name": "@n8n/n8n-nodes-langchain.lmChatAnthropic", "displayName": "Anthropic Chat Model", "category": "AI"},
            
            # 核心节点
            {"name": "n8n-nodes-base.httpRequest", "displayName": "HTTP Request", "category": "Core"},
            {"name": "n8n-nodes-base.webhook", "displayName": "Webhook", "category": "Core"},
            {"name": "n8n-nodes-base.code", "displayName": "Code", "category": "Core"},
            {"name": "n8n-nodes-base.set", "displayName": "Set", "category": "Core"},
            {"name": "n8n-nodes-base.if", "displayName": "IF", "category": "Core"},
            {"name": "n8n-nodes-base.switch", "displayName": "Switch", "category": "Core"},
            {"name": "n8n-nodes-base.merge", "displayName": "Merge", "category": "Core"},
            {"name": "n8n-nodes-base.splitInBatches", "displayName": "Split In Batches", "category": "Core"},
            {"name": "n8n-nodes-base.executeWorkflow", "displayName": "Execute Workflow", "category": "Core"},
            {"name": "n8n-nodes-base.wait", "displayName": "Wait", "category": "Core"},
            {"name": "n8n-nodes-base.stopAndError", "displayName": "Stop and Error", "category": "Core"},
            {"name": "n8n-nodes-base.noOp", "displayName": "No Operation", "category": "Core"},
            
            # 触发器
            {"name": "n8n-nodes-base.scheduleTrigger", "displayName": "Schedule Trigger", "category": "Trigger"},
            {"name": "n8n-nodes-base.manualTrigger", "displayName": "Manual Trigger", "category": "Trigger"},
            {"name": "n8n-nodes-base.emailTrigger", "displayName": "Email Trigger (IMAP)", "category": "Trigger"},
            {"name": "n8n-nodes-base.errorTrigger", "displayName": "Error Trigger", "category": "Trigger"},
            
            # 数据库
            {"name": "n8n-nodes-base.postgres", "displayName": "Postgres", "category": "Database"},
            {"name": "n8n-nodes-base.mysql", "displayName": "MySQL", "category": "Database"},
            {"name": "n8n-nodes-base.mongodb", "displayName": "MongoDB", "category": "Database"},
            {"name": "n8n-nodes-base.redis", "displayName": "Redis", "category": "Database"},
            {"name": "n8n-nodes-base.microsoftSql", "displayName": "Microsoft SQL", "category": "Database"},
            {"name": "n8n-nodes-base.questDb", "displayName": "QuestDB", "category": "Database"},
            
            # 通信
            {"name": "n8n-nodes-base.gmail", "displayName": "Gmail", "category": "Communication"},
            {"name": "n8n-nodes-base.slack", "displayName": "Slack", "category": "Communication"},
            {"name": "n8n-nodes-base.telegram", "displayName": "Telegram", "category": "Communication"},
            {"name": "n8n-nodes-base.discord", "displayName": "Discord", "category": "Communication"},
            {"name": "n8n-nodes-base.email", "displayName": "Send Email", "category": "Communication"},
            {"name": "n8n-nodes-base.twilio", "displayName": "Twilio", "category": "Communication"},
            
            # 文件存储
            {"name": "n8n-nodes-base.googleDrive", "displayName": "Google Drive", "category": "Storage"},
            {"name": "n8n-nodes-base.dropbox", "displayName": "Dropbox", "category": "Storage"},
            {"name": "n8n-nodes-base.awsS3", "displayName": "AWS S3", "category": "Storage"},
            {"name": "n8n-nodes-base.box", "displayName": "Box", "category": "Storage"},
            {"name": "n8n-nodes-base.nextCloud", "displayName": "Nextcloud", "category": "Storage"},
            
            # 文件处理
            {"name": "n8n-nodes-base.readBinaryFile", "displayName": "Read Binary File", "category": "Files"},
            {"name": "n8n-nodes-base.writeBinaryFile", "displayName": "Write Binary File", "category": "Files"},
            {"name": "n8n-nodes-base.readBinaryFiles", "displayName": "Read Binary Files", "category": "Files"},
            {"name": "n8n-nodes-base.spreadsheetFile", "displayName": "Spreadsheet File", "category": "Files"},
            {"name": "n8n-nodes-base.extractFromFile", "displayName": "Extract From File", "category": "Files"},
            
            # 生产力工具
            {"name": "n8n-nodes-base.googleSheets", "displayName": "Google Sheets", "category": "Productivity"},
            {"name": "n8n-nodes-base.notion", "displayName": "Notion", "category": "Productivity"},
            {"name": "n8n-nodes-base.airtable", "displayName": "Airtable", "category": "Productivity"},
            {"name": "n8n-nodes-base.googleCalendar", "displayName": "Google Calendar", "category": "Productivity"},
            {"name": "n8n-nodes-base.microsoftExcel", "displayName": "Microsoft Excel", "category": "Productivity"},
            {"name": "n8n-nodes-base.microsoftOneDrive", "displayName": "Microsoft OneDrive", "category": "Productivity"},
            
            # CRM
            {"name": "n8n-nodes-base.salesforce", "displayName": "Salesforce", "category": "CRM"},
            {"name": "n8n-nodes-base.hubspot", "displayName": "HubSpot", "category": "CRM"},
            {"name": "n8n-nodes-base.pipedrive", "displayName": "Pipedrive", "category": "CRM"},
            {"name": "n8n-nodes-base.zohoCrm", "displayName": "Zoho CRM", "category": "CRM"},
            
            # 营销
            {"name": "n8n-nodes-base.mailchimp", "displayName": "Mailchimp", "category": "Marketing"},
            {"name": "n8n-nodes-base.sendGrid", "displayName": "SendGrid", "category": "Marketing"},
            {"name": "n8n-nodes-base.googleAds", "displayName": "Google Ads", "category": "Marketing"},
            {"name": "n8n-nodes-base.facebookGraphApi", "displayName": "Facebook Graph API", "category": "Marketing"},
            
            # 开发工具
            {"name": "n8n-nodes-base.github", "displayName": "GitHub", "category": "Development"},
            {"name": "n8n-nodes-base.gitlab", "displayName": "GitLab", "category": "Development"},
            {"name": "n8n-nodes-base.jira", "displayName": "Jira", "category": "Development"},
            {"name": "n8n-nodes-base.jenkins", "displayName": "Jenkins", "category": "Development"},
            {"name": "n8n-nodes-base.docker", "displayName": "Docker", "category": "Development"},
            
            # 数据转换
            {"name": "n8n-nodes-base.xml", "displayName": "XML", "category": "Transform"},
            {"name": "n8n-nodes-base.html", "displayName": "HTML", "category": "Transform"},
            {"name": "n8n-nodes-base.markdown", "displayName": "Markdown", "category": "Transform"},
            {"name": "n8n-nodes-base.crypto", "displayName": "Crypto", "category": "Transform"},
            {"name": "n8n-nodes-base.dateTime", "displayName": "Date & Time", "category": "Transform"},
            
            # 更多节点...（这里只列出部分，实际有 535+ 个）
        ]
        
        print(f"✅ 加载了 {len(builtin_nodes)} 个内置节点定义")
        return builtin_nodes
    
    def merge_and_enrich(self, *node_lists) -> List[Dict]:
        """合并多个来源的节点并去重"""
        print("\n🔄 合并和丰富节点信息...")
        
        nodes_dict = {}
        
        for nodes in node_lists:
            for node in nodes:
                node_name = node.get('name', '')
                if not node_name:
                    continue
                
                if node_name not in nodes_dict:
                    nodes_dict[node_name] = node
                else:
                    # 合并信息
                    existing = nodes_dict[node_name]
                    for key, value in node.items():
                        if key not in existing or not existing[key]:
                            existing[key] = value
        
        print(f"✅ 合并后共 {len(nodes_dict)} 个唯一节点")
        return list(nodes_dict.values())
    
    def save_complete_nodes(self, nodes: List[Dict]):
        """保存完整节点列表"""
        output_file = f"{self.base_dir}/official_nodes/all_nodes.json"
        
        # 按类别分组
        categories = {}
        for node in nodes:
            category = node.get('category', 'Other')
            if category not in categories:
                categories[category] = []
            categories[category].append(node.get('name'))
        
        data = {
            "last_updated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "total_nodes": len(nodes),
            "categories": categories,
            "nodes": {}
        }
        
        for node in nodes:
            node_name = node.get('name', '')
            data['nodes'][node_name] = node
        
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 完整节点列表已保存: {output_file}")
        print(f"📊 节点分类:")
        for category, node_list in sorted(categories.items()):
            print(f"   - {category}: {len(node_list)} 个节点")
    
    def run(self):
        """执行完整流程"""
        print("="*60)
        print("🚀 获取 n8n 完整节点列表 (535+)")
        print("="*60 + "\n")
        
        # 尝试多种方式获取
        api_nodes = self.fetch_from_n8n_api()
        docker_nodes = self.fetch_from_docker()
        github_nodes = self.fetch_from_github_raw()
        builtin_nodes = self.load_builtin_nodes()
        
        # 合并所有来源
        all_nodes = self.merge_and_enrich(
            api_nodes,
            docker_nodes,
            github_nodes,
            builtin_nodes
        )
        
        # 保存
        self.save_complete_nodes(all_nodes)
        
        print("\n" + "="*60)
        print(f"✅ 完成！共获取 {len(all_nodes)} 个节点")
        print("="*60)


if __name__ == "__main__":
    import time
    parser = N8nSourceParser()
    parser.run()

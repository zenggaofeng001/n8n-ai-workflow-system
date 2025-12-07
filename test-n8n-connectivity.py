#!/usr/bin/env python3
"""
n8n AI 系统连接性完整测试脚本
"""
import requests
import json
import time
from datetime import datetime

class N8nConnectivityTest:
    def __init__(self):
        self.n8n_url = "http://localhost:5679"
        self.ai_backend_url = "http://localhost:8010"
        self.results = []
        
    def log(self, test_name, status, details=""):
        """记录测试结果"""
        result = {
            "test": test_name,
            "status": status,
            "details": details,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        self.results.append(result)
        
        # 打印结果
        status_icon = "✅" if status == "PASS" else "❌" if status == "FAIL" else "⚠️"
        print(f"{status_icon} {test_name}: {status}")
        if details:
            print(f"   {details}")
    
    def test_n8n_web_interface(self):
        """测试 n8n Web 界面"""
        try:
            response = requests.get(self.n8n_url, timeout=5)
            if response.status_code == 200:
                self.log("n8n Web 界面", "PASS", f"状态码: {response.status_code}")
            else:
                self.log("n8n Web 界面", "WARN", f"状态码: {response.status_code}")
        except Exception as e:
            self.log("n8n Web 界面", "FAIL", str(e))
    
    def test_ai_backend_health(self):
        """测试 AI 后端健康状态"""
        try:
            response = requests.get(f"{self.ai_backend_url}/health", timeout=5)
            if response.status_code == 200:
                data = response.json()
                details = f"主要模型: {data.get('primary_model', 'N/A')}, 备用模型: {data.get('fallback_model', 'N/A')}"
                self.log("AI 后端服务", "PASS", details)
            else:
                self.log("AI 后端服务", "FAIL", f"状态码: {response.status_code}")
        except Exception as e:
            self.log("AI 后端服务", "FAIL", str(e))
    
    def test_ai_chat(self):
        """测试 AI 聊天功能"""
        try:
            payload = {
                "message": "测试连接",
                "context": {},
                "history": []
            }
            response = requests.post(
                f"{self.ai_backend_url}/ai/chat",
                json=payload,
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                resp_text = data.get('response', '')[:50]
                self.log("AI 聊天接口", "PASS", f"响应: {resp_text}...")
            else:
                self.log("AI 聊天接口", "FAIL", f"状态码: {response.status_code}")
        except Exception as e:
            self.log("AI 聊天接口", "FAIL", str(e))
    
    def test_docker_containers(self):
        """测试 Docker 容器管理"""
        try:
            response = requests.get(
                f"{self.ai_backend_url}/docker/containers",
                timeout=5
            )
            if response.status_code == 200:
                containers = response.json()
                details = f"找到 {len(containers)} 个容器"
                self.log("Docker 容器管理", "PASS", details)
            else:
                self.log("Docker 容器管理", "FAIL", f"状态码: {response.status_code}")
        except Exception as e:
            self.log("Docker 容器管理", "FAIL", str(e))
    
    def test_workflow_generation(self):
        """测试工作流生成功能"""
        try:
            payload = {
                "prompt": "创建一个简单的 HTTP 请求工作流"
            }
            response = requests.post(
                f"{self.ai_backend_url}/ai/generate-stream",
                json=payload,
                timeout=15
            )
            if response.status_code == 200:
                data = response.json()
                workflow = data.get('workflow', {})
                nodes_count = len(workflow.get('nodes', []))
                self.log("工作流生成", "PASS", f"生成了 {nodes_count} 个节点")
            else:
                self.log("工作流生成", "FAIL", f"状态码: {response.status_code}")
        except Exception as e:
            self.log("工作流生成", "FAIL", str(e))
    
    def test_node_validation(self):
        """测试节点验证功能"""
        try:
            test_workflow = {
                "workflow": {
                    "nodes": [
                        {"type": "n8n-nodes-base.manualTrigger", "name": "Manual Trigger"},
                        {"type": "n8n-nodes-base.httpRequest", "name": "HTTP Request"}
                    ]
                }
            }
            response = requests.post(
                f"{self.ai_backend_url}/n8n/validate-nodes",
                json=test_workflow,
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                valid = data.get('valid', False)
                status = "PASS" if valid else "WARN"
                self.log("节点验证功能", status, f"验证结果: {valid}")
            else:
                self.log("节点验证功能", "FAIL", f"状态码: {response.status_code}")
        except Exception as e:
            self.log("节点验证功能", "FAIL", str(e))
    
    def run_all_tests(self):
        """运行所有测试"""
        print("\n" + "="*60)
        print("🔍 n8n AI 系统连接性测试")
        print("="*60 + "\n")
        
        print("📡 基础连接性测试")
        print("-" * 40)
        self.test_n8n_web_interface()
        self.test_ai_backend_health()
        
        print("\n🤖 AI 功能测试")
        print("-" * 40)
        self.test_ai_chat()
        self.test_workflow_generation()
        self.test_node_validation()
        
        print("\n🐳 Docker 集成测试")
        print("-" * 40)
        self.test_docker_containers()
        
        # 统计结果
        print("\n" + "="*60)
        print("📊 测试结果统计")
        print("="*60)
        
        passed = sum(1 for r in self.results if r['status'] == 'PASS')
        failed = sum(1 for r in self.results if r['status'] == 'FAIL')
        warned = sum(1 for r in self.results if r['status'] == 'WARN')
        total = len(self.results)
        
        print(f"✅ 通过: {passed}/{total}")
        print(f"❌ 失败: {failed}/{total}")
        print(f"⚠️  警告: {warned}/{total}")
        
        if failed > 0:
            print("\n失败的测试:")
            for r in self.results:
                if r['status'] == 'FAIL':
                    print(f"  - {r['test']}: {r['details']}")
        
        print("\n" + "="*60)
        return passed, failed, warned

if __name__ == "__main__":
    tester = N8nConnectivityTest()
    tester.run_all_tests()

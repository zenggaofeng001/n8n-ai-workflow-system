"""
n8n 完整实战测试 - 使用真实 API 密钥
"""

import requests
import json
from datetime import datetime

class N8nFullTest:
    def __init__(self):
        self.n8n_url = "http://localhost:5679"
        self.api_url = f"{self.n8n_url}/api/v1"
        self.api_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MDAzNDI2fQ.E9ob5aI9mXiVm8W54wUAxLaJMqqkDc2Po0fv08tiU04"
        
        self.headers = {
            'Content-Type': 'application/json',
            'X-N8N-API-KEY': self.api_key
        }
        
        self.test_results = []
        
    def test_api_connection(self):
        """测试 API 连接"""
        print("\n" + "="*60)
        print("Test 1: API Connection with Authentication")
        print("="*60)
        
        try:
            response = requests.get(f"{self.api_url}/workflows", headers=self.headers, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                workflows = data.get('data', [])
                print(f"✓ API Connection: SUCCESS")
                print(f"  Existing workflows: {len(workflows)}")
                
                if workflows:
                    print(f"\n  Workflow list:")
                    for wf in workflows[:5]:
                        print(f"    - {wf.get('name')} (ID: {wf.get('id')})")
                
                self.test_results.append({'test': 'API Connection', 'status': 'PASS'})
                return True
            else:
                print(f"✗ API Connection: FAIL (Status: {response.status_code})")
                self.test_results.append({'test': 'API Connection', 'status': 'FAIL'})
                return False
                
        except Exception as e:
            print(f"✗ API Connection: ERROR - {e}")
            self.test_results.append({'test': 'API Connection', 'status': 'ERROR'})
            return False
    
    def test_create_workflow_from_module(self):
        """测试从功能模块创建工作流"""
        print("\n" + "="*60)
        print("Test 2: Create Workflow from Module")
        print("="*60)
        
        try:
            # 加载功能模块
            with open('complete_knowledge_base/functional_modules/complete_library.json', 'r', encoding='utf-8') as f:
                library = json.load(f)
            
            # 使用文生图模块
            module = library['modules']['text_to_image']
            print(f"\nUsing module: {module['name']}")
            print(f"Description: {module['description']}")
            
            # 构建工作流
            workflow = {
                "name": f"AI Image Generator - {datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "nodes": [
                    {
                        "parameters": {
                            "httpMethod": "POST",
                            "path": "generate-image",
                            "responseMode": "responseNode",
                            "options": {}
                        },
                        "id": "webhook_node",
                        "name": "Webhook",
                        "type": "n8n-nodes-base.webhook",
                        "typeVersion": 1.1,
                        "position": [240, 300],
                        "webhookId": "generate-image"
                    },
                    {
                        "parameters": {
                            "resource": "image",
                            "operation": "generate",
                            "prompt": "={{ $json.prompt }}",
                            "options": {
                                "size": "1024x1024",
                                "quality": "standard"
                            }
                        },
                        "id": "openai_node",
                        "name": "Generate Image",
                        "type": "n8n-nodes-base.openAi",
                        "typeVersion": 1.3,
                        "position": [460, 300]
                    },
                    {
                        "parameters": {
                            "respondWith": "json",
                            "responseBody": "={{ $json }}"
                        },
                        "id": "respond_node",
                        "name": "Respond to Webhook",
                        "type": "n8n-nodes-base.respondToWebhook",
                        "typeVersion": 1,
                        "position": [680, 300]
                    }
                ],
                "connections": {
                    "Webhook": {
                        "main": [[{"node": "Generate Image", "type": "main", "index": 0}]]
                    },
                    "Generate Image": {
                        "main": [[{"node": "Respond to Webhook", "type": "main", "index": 0}]]
                    }
                },
                "settings": {
                    "executionOrder": "v1"
                }
            }
            
            print(f"\nWorkflow structure:")
            print(f"  Nodes: {len(workflow['nodes'])}")
            print(f"  Connections: {len(workflow['connections'])}")
            
            # 创建工作流
            response = requests.post(
                f"{self.api_url}/workflows",
                headers=self.headers,
                json=workflow,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                created = response.json()
                print(f"\n✓ Workflow Created: SUCCESS")
                print(f"  ID: {created.get('id')}")
                print(f"  Name: {created.get('name')}")
                print(f"  URL: {self.n8n_url}/workflow/{created.get('id')}")
                
                self.test_results.append({
                    'test': 'Create Workflow',
                    'status': 'PASS',
                    'workflow_id': created.get('id')
                })
                return created.get('id')
            else:
                print(f"\n✗ Workflow Creation: FAIL")
                print(f"  Status: {response.status_code}")
                print(f"  Response: {response.text[:200]}")
                self.test_results.append({'test': 'Create Workflow', 'status': 'FAIL'})
                return None
                
        except Exception as e:
            print(f"\n✗ Workflow Creation: ERROR - {e}")
            self.test_results.append({'test': 'Create Workflow', 'status': 'ERROR'})
            return None
    
    def test_knowledge_base_integration(self):
        """测试知识库集成"""
        print("\n" + "="*60)
        print("Test 3: Knowledge Base Integration")
        print("="*60)
        
        try:
            # 测试节点知识库
            with open('complete_knowledge_base/official_nodes/nodes_complete.json', 'r', encoding='utf-8') as f:
                nodes_data = json.load(f)
            
            print(f"\n✓ Node Knowledge Base:")
            print(f"  Total nodes: {nodes_data.get('total_nodes')}")
            print(f"  Categories: {len(nodes_data.get('categories', {}))}")
            
            # 测试功能模块库
            with open('complete_knowledge_base/functional_modules/complete_library.json', 'r', encoding='utf-8') as f:
                modules_data = json.load(f)
            
            print(f"\n✓ Module Library:")
            print(f"  Total modules: {len(modules_data.get('modules', {}))}")
            print(f"  Categories: {len(modules_data.get('categories', {}))}")
            
            # 测试 AI 知识
            with open('complete_knowledge_base/ai_core/prompt_engineering_guide.json', 'r', encoding='utf-8') as f:
                prompt_guide = json.load(f)
            
            print(f"\n✓ AI Prompt Guide:")
            print(f"  Sections: {len(prompt_guide.get('sections', {}))}")
            
            with open('complete_knowledge_base/ai_core/mcp_knowledge_base.json', 'r', encoding='utf-8') as f:
                mcp_knowledge = json.load(f)
            
            print(f"\n✓ MCP Knowledge Base:")
            print(f"  Sections: {len(mcp_knowledge.get('sections', {}))}")
            
            self.test_results.append({'test': 'Knowledge Base', 'status': 'PASS'})
            return True
            
        except Exception as e:
            print(f"\n✗ Knowledge Base: ERROR - {e}")
            self.test_results.append({'test': 'Knowledge Base', 'status': 'ERROR'})
            return False
    
    def test_node_search(self):
        """测试节点搜索"""
        print("\n" + "="*60)
        print("Test 4: Node Search Functionality")
        print("="*60)
        
        try:
            with open('complete_knowledge_base/official_nodes/nodes_complete.json', 'r', encoding='utf-8') as f:
                nodes_data = json.load(f)
            
            # 搜索 OpenAI 节点
            search_term = "openai"
            results = []
            
            for node_name, node_info in nodes_data['nodes'].items():
                if search_term in node_name.lower():
                    results.append({
                        'name': node_info.get('displayName', node_name),
                        'type': node_name,
                        'description': node_info.get('description', '')
                    })
            
            print(f"\nSearch for '{search_term}':")
            print(f"  Found: {len(results)} nodes")
            
            for node in results[:3]:
                print(f"\n  - {node['name']}")
                print(f"    Type: {node['type']}")
                print(f"    Description: {node['description'][:80]}...")
            
            self.test_results.append({'test': 'Node Search', 'status': 'PASS'})
            return True
            
        except Exception as e:
            print(f"\n✗ Node Search: ERROR - {e}")
            self.test_results.append({'test': 'Node Search', 'status': 'ERROR'})
            return False
    
    def generate_report(self):
        """生成测试报告"""
        print("\n" + "="*60)
        print("TEST REPORT")
        print("="*60)
        
        total = len(self.test_results)
        passed = sum(1 for r in self.test_results if r['status'] == 'PASS')
        failed = sum(1 for r in self.test_results if r['status'] in ['FAIL', 'ERROR'])
        
        print(f"\nTotal Tests: {total}")
        print(f"Passed: {passed} ✓")
        print(f"Failed: {failed} ✗")
        print(f"Pass Rate: {(passed/total*100):.1f}%")
        
        print(f"\nDetailed Results:")
        for result in self.test_results:
            status_icon = "✓" if result['status'] == 'PASS' else "✗"
            print(f"  {status_icon} {result['test']}: {result['status']}")
        
        # 保存报告
        report = {
            'timestamp': datetime.now().isoformat(),
            'n8n_url': self.n8n_url,
            'total': total,
            'passed': passed,
            'failed': failed,
            'results': self.test_results
        }
        
        with open('full_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"\nReport saved: full_test_report.json")
        
        return passed == total
    
    def run_all_tests(self):
        """运行所有测试"""
        print("="*60)
        print("n8n SUPER BRAIN - FULL LIVE TEST")
        print("="*60)
        print(f"\nTarget: {self.n8n_url}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 运行测试
        self.test_api_connection()
        workflow_id = self.test_create_workflow_from_module()
        self.test_knowledge_base_integration()
        self.test_node_search()
        
        # 生成报告
        success = self.generate_report()
        
        print("\n" + "="*60)
        if success:
            print("✓ ALL TESTS PASSED!")
            print("System is ready for production use.")
        else:
            print("⚠ Some tests failed. Please check the report.")
        print("="*60 + "\n")
        
        if workflow_id:
            print(f"🎉 Created workflow URL:")
            print(f"   {self.n8n_url}/workflow/{workflow_id}")
            print(f"\nYou can now open this workflow in n8n!\n")
        
        return success


if __name__ == "__main__":
    tester = N8nFullTest()
    tester.run_all_tests()

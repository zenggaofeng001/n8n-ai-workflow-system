#!/usr/bin/env python3
"""
测试完整的 n8n AI 系统
"""

import requests
import json
import time

class N8nAITester:
    """n8n AI 完整系统测试器"""
    
    def __init__(self):
        self.ai_backend = 'http://localhost:8020'
        self.n8n_api = 'http://localhost:5679/api/v1'
        
        print("=" * 60)
        print("🧪 n8n AI 完整系统测试")
        print("=" * 60)
    
    def test_backend_health(self):
        """测试后端健康状态"""
        print("\n[1/5] 测试 AI 后端服务...")
        
        try:
            response = requests.get(f'{self.ai_backend}/health', timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ AI 后端正常")
                print(f"   Gemini: {'✅' if data.get('gemini') else '❌'}")
                print(f"   节点数: {data.get('nodes', 0)}")
                return True
            else:
                print(f"❌ 后端返回错误: {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 连接失败: {e}")
            print("\n请先启动 AI 后端服务:")
            print("  python n8n_ai_backend.py")
            return False
    
    def test_workflow_generation(self):
        """测试工作流生成"""
        print("\n[2/5] 测试工作流生成...")
        
        try:
            response = requests.post(
                f'{self.ai_backend}/api/generate-workflow',
                json={
                    "prompt": "创建一个简单的工作流，包含一个开始节点和一个HTTP请求节点"
                },
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    workflow = data.get('workflow', {})
                    print(f"✅ 工作流生成成功")
                    print(f"   名称: {workflow.get('name', 'N/A')}")
                    print(f"   节点数: {len(workflow.get('nodes', []))}")
                    return True, workflow
                else:
                    print(f"❌ 生成失败: {data.get('error')}")
                    return False, None
            else:
                print(f"❌ API 返回错误: {response.status_code}")
                return False, None
        
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            return False, None
    
    def test_node_search(self):
        """测试节点搜索"""
        print("\n[3/5] 测试节点搜索...")
        
        try:
            response = requests.get(
                f'{self.ai_backend}/api/search-nodes',
                params={"query": "HTTP"},
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                nodes = data.get('nodes', [])
                
                print(f"✅ 搜索成功")
                print(f"   找到 {len(nodes)} 个节点")
                
                if nodes:
                    print(f"   示例: {nodes[0].get('displayName', 'N/A')}")
                
                return True
            else:
                print(f"❌ 搜索失败: {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            return False
    
    def test_node_explanation(self):
        """测试节点解释"""
        print("\n[4/5] 测试节点解释...")
        
        try:
            response = requests.post(
                f'{self.ai_backend}/api/explain-node',
                json={
                    "node_type": "n8n-nodes-base.httpRequest"
                },
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    explanation = data.get('explanation', '')
                    print(f"✅ 节点解释成功")
                    print(f"   内容长度: {len(explanation)} 字符")
                    print(f"   预览: {explanation[:100]}...")
                    return True
                else:
                    print(f"❌ 解释失败: {data.get('error')}")
                    return False
            else:
                print(f"❌ API 返回错误: {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            return False
    
    def test_n8n_connection(self):
        """测试 n8n 连接"""
        print("\n[5/5] 测试 n8n 连接...")
        
        try:
            response = requests.get(f'{self.n8n_api}/workflows', timeout=5)
            
            if response.status_code == 200:
                workflows = response.json().get('data', [])
                print(f"✅ n8n 连接正常")
                print(f"   工作流数: {len(workflows)}")
                return True
            else:
                print(f"⚠️  n8n 返回: {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 连接失败: {e}")
            return False
    
    def generate_report(self, results):
        """生成测试报告"""
        print("\n" + "=" * 60)
        print("📊 测试报告")
        print("=" * 60)
        
        passed = sum(1 for r in results.values() if r)
        total = len(results)
        
        print(f"\n测试结果: {passed}/{total} 通过")
        print()
        
        for test, result in results.items():
            icon = "✅" if result else "❌"
            print(f"{icon} {test}")
        
        print("\n" + "=" * 60)
        
        if passed == total:
            print("✅ 所有测试通过！n8n AI 系统可以正常使用")
            print("\n下一步:")
            print("1. 在浏览器中安装 Tampermonkey 脚本")
            print("   脚本文件: n8n-ai-integration.user.js")
            print("2. 访问 n8n: http://localhost:5679")
            print("3. 在右下角看到 AI 助手面板")
            print("4. 开始使用 AI 创建工作流！")
        else:
            print(f"⚠️  {total - passed} 个测试失败")
            print("\n建议:")
            
            if not results.get('AI 后端服务'):
                print("  - 启动 AI 后端: python n8n_ai_backend.py")
            
            if not results.get('n8n 连接'):
                print("  - 确认 n8n 正在运行: docker ps")
        
        print("=" * 60)
    
    def run_all_tests(self):
        """运行所有测试"""
        results = {}
        
        # 1. 测试后端
        backend_ok = self.test_backend_health()
        results['AI 后端服务'] = backend_ok
        
        if not backend_ok:
            print("\n❌ AI 后端未运行，跳过其他测试")
            self.generate_report(results)
            return
        
        # 2. 测试工作流生成
        workflow_ok, workflow = self.test_workflow_generation()
        results['工作流生成'] = workflow_ok
        
        # 3. 测试节点搜索
        search_ok = self.test_node_search()
        results['节点搜索'] = search_ok
        
        # 4. 测试节点解释
        explain_ok = self.test_node_explanation()
        results['节点解释'] = explain_ok
        
        # 5. 测试 n8n 连接
        n8n_ok = self.test_n8n_connection()
        results['n8n 连接'] = n8n_ok
        
        # 生成报告
        self.generate_report(results)


def main():
    """主函数"""
    tester = N8nAITester()
    tester.run_all_tests()


if __name__ == '__main__':
    main()

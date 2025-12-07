#!/usr/bin/env python3
"""
测试 n8n AI 智能创建工作流功能
"""

import requests
import json
import time

class AIWorkflowTester:
    """AI 工作流创建测试器"""
    
    def __init__(self):
        self.gemini_url = 'http://localhost:8010'
        self.n8n_url = 'http://localhost:5679'
        
        print("=" * 60)
        print("🤖 n8n AI 智能工作流创建测试")
        print("=" * 60)
    
    def test_health(self):
        """测试服务健康状态"""
        print("\n[1/4] 测试服务健康状态...")
        
        try:
            # 测试 Gemini Agent
            response = requests.get(f'{self.gemini_url}/health', timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Gemini Agent 服务正常")
                print(f"   主模型: {data.get('primary_model')}")
                print(f"   备用模型: {data.get('fallback_model')}")
                print(f"   Gemini 配置: {'✅' if data.get('gemini_configured') else '❌'}")
                print(f"   DeepSeek 配置: {'✅' if data.get('deepseek_configured') else '❌'}")
                return True
            else:
                print(f"❌ Gemini Agent 返回错误: {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 连接失败: {e}")
            return False
    
    def test_workflow_generation(self):
        """测试工作流生成"""
        print("\n[2/4] 测试 AI 工作流生成...")
        
        # 测试用例
        test_cases = [
            {
                "name": "简单测试",
                "prompt": "创建一个简单的工作流，每天早上9点发送一封邮件",
                "expected_nodes": ["scheduleTrigger", "gmail"]
            },
            {
                "name": "数据处理测试",
                "prompt": "创建一个工作流，从API获取数据，处理后保存到数据库",
                "expected_nodes": ["httpRequest", "code", "mysql"]
            }
        ]
        
        results = []
        
        for test_case in test_cases:
            print(f"\n测试用例: {test_case['name']}")
            print(f"提示词: {test_case['prompt']}")
            
            try:
                # 调用 AI 生成工作流
                response = requests.post(
                    f'{self.gemini_url}/generate-workflow',
                    json={
                        "prompt": test_case['prompt'],
                        "use_fallback": False
                    },
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if data.get('success'):
                        workflow = data.get('workflow', {})
                        nodes = workflow.get('nodes', [])
                        
                        print(f"✅ 生成成功")
                        print(f"   节点数: {len(nodes)}")
                        print(f"   节点类型: {[n.get('type') for n in nodes]}")
                        
                        # 检查是否包含预期节点
                        node_types = [n.get('type', '') for n in nodes]
                        has_expected = any(
                            expected in str(node_types) 
                            for expected in test_case['expected_nodes']
                        )
                        
                        results.append({
                            'test': test_case['name'],
                            'success': True,
                            'has_expected_nodes': has_expected,
                            'node_count': len(nodes)
                        })
                    else:
                        print(f"❌ 生成失败: {data.get('error')}")
                        results.append({
                            'test': test_case['name'],
                            'success': False,
                            'error': data.get('error')
                        })
                else:
                    print(f"❌ API 返回错误: {response.status_code}")
                    results.append({
                        'test': test_case['name'],
                        'success': False,
                        'error': f"HTTP {response.status_code}"
                    })
            
            except Exception as e:
                print(f"❌ 请求失败: {e}")
                results.append({
                    'test': test_case['name'],
                    'success': False,
                    'error': str(e)
                })
            
            time.sleep(2)  # 避免请求过快
        
        return results
    
    def test_chat_interface(self):
        """测试聊天界面"""
        print("\n[3/4] 测试聊天界面...")
        
        try:
            response = requests.post(
                f'{self.gemini_url}/chat',
                json={
                    "message": "你好，请介绍一下你的功能",
                    "conversation_id": "test-001"
                },
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    print(f"✅ 聊天功能正常")
                    print(f"   回复: {data.get('response', '')[:100]}...")
                    return True
                else:
                    print(f"❌ 聊天失败: {data.get('error')}")
                    return False
            else:
                print(f"❌ API 返回错误: {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 请求失败: {e}")
            return False
    
    def test_node_search(self):
        """测试节点搜索"""
        print("\n[4/4] 测试节点搜索功能...")
        
        search_queries = [
            "HTTP",
            "邮件",
            "数据库",
            "AI"
        ]
        
        results = []
        
        for query in search_queries:
            try:
                response = requests.get(
                    f'{self.gemini_url}/search-nodes',
                    params={"query": query},
                    timeout=5
                )
                
                if response.status_code == 200:
                    data = response.json()
                    nodes = data.get('nodes', [])
                    
                    print(f"✅ 搜索 '{query}': 找到 {len(nodes)} 个节点")
                    if nodes:
                        print(f"   示例: {nodes[0].get('displayName', 'N/A')}")
                    
                    results.append({
                        'query': query,
                        'success': True,
                        'count': len(nodes)
                    })
                else:
                    print(f"❌ 搜索 '{query}' 失败: {response.status_code}")
                    results.append({
                        'query': query,
                        'success': False
                    })
            
            except Exception as e:
                print(f"❌ 搜索 '{query}' 失败: {e}")
                results.append({
                    'query': query,
                    'success': False,
                    'error': str(e)
                })
        
        return results
    
    def generate_report(self, health_ok, workflow_results, chat_ok, search_results):
        """生成测试报告"""
        print("\n" + "=" * 60)
        print("📊 测试报告")
        print("=" * 60)
        
        # 服务健康
        print(f"\n1. 服务健康: {'✅ 正常' if health_ok else '❌ 异常'}")
        
        # 工作流生成
        print(f"\n2. 工作流生成:")
        successful_workflows = sum(1 for r in workflow_results if r.get('success'))
        print(f"   成功: {successful_workflows}/{len(workflow_results)}")
        
        for result in workflow_results:
            status = "✅" if result.get('success') else "❌"
            print(f"   {status} {result['test']}")
            if not result.get('success'):
                print(f"      错误: {result.get('error', 'Unknown')}")
        
        # 聊天功能
        print(f"\n3. 聊天功能: {'✅ 正常' if chat_ok else '❌ 异常'}")
        
        # 节点搜索
        print(f"\n4. 节点搜索:")
        successful_searches = sum(1 for r in search_results if r.get('success'))
        print(f"   成功: {successful_searches}/{len(search_results)}")
        
        for result in search_results:
            status = "✅" if result.get('success') else "❌"
            count = result.get('count', 0)
            print(f"   {status} '{result['query']}': {count} 个节点")
        
        # 总体评估
        print("\n" + "=" * 60)
        
        all_tests = [
            health_ok,
            successful_workflows == len(workflow_results),
            chat_ok,
            successful_searches == len(search_results)
        ]
        
        passed = sum(all_tests)
        total = len(all_tests)
        
        if passed == total:
            print("✅ 所有测试通过！AI 工作流创建功能正常运行")
        elif passed >= total * 0.75:
            print(f"⚠️  大部分测试通过 ({passed}/{total})，部分功能可能需要检查")
        else:
            print(f"❌ 多个测试失败 ({passed}/{total})，需要排查问题")
        
        print("=" * 60)
        
        # 保存报告
        report_data = {
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'health': health_ok,
            'workflow_generation': workflow_results,
            'chat': chat_ok,
            'node_search': search_results,
            'summary': {
                'total_tests': total,
                'passed': passed,
                'success_rate': f"{passed/total*100:.1f}%"
            }
        }
        
        with open('ai_workflow_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 详细报告已保存到: ai_workflow_test_report.json")
    
    def run_all_tests(self):
        """运行所有测试"""
        print("\n开始测试...")
        
        # 1. 健康检查
        health_ok = self.test_health()
        
        if not health_ok:
            print("\n❌ 服务未正常运行，终止测试")
            return
        
        # 2. 工作流生成测试
        workflow_results = self.test_workflow_generation()
        
        # 3. 聊天测试
        chat_ok = self.test_chat_interface()
        
        # 4. 节点搜索测试
        search_results = self.test_node_search()
        
        # 5. 生成报告
        self.generate_report(health_ok, workflow_results, chat_ok, search_results)


def main():
    """主函数"""
    tester = AIWorkflowTester()
    tester.run_all_tests()


if __name__ == '__main__':
    main()

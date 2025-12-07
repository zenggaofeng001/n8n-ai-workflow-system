#!/usr/bin/env python3
"""
测试 n8n AI 相关服务
"""

import requests
import json

class N8nAIServiceTester:
    """n8n AI 服务测试器"""
    
    def __init__(self):
        self.services = {
            'n8n': 'http://localhost:5679',
            'workflow_browser': 'http://localhost:8000',
            'import_service': 'http://localhost:8001',
            'gemini_agent': 'http://localhost:8010'
        }
        
        print("=" * 60)
        print("🧪 n8n AI 服务测试")
        print("=" * 60)
    
    def test_service(self, name, url, endpoint=''):
        """测试单个服务"""
        try:
            response = requests.get(f'{url}{endpoint}', timeout=5)
            
            if response.status_code == 200:
                print(f"✅ {name}: 正常运行")
                return True
            else:
                print(f"⚠️  {name}: HTTP {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ {name}: 连接失败 - {e}")
            return False
    
    def test_all_services(self):
        """测试所有服务"""
        print("\n检查服务状态...")
        print("-" * 60)
        
        results = {}
        
        # 测试 n8n
        results['n8n'] = self.test_service('n8n 主服务', self.services['n8n'], '/healthz')
        
        # 测试工作流浏览器
        results['workflow_browser'] = self.test_service('工作流浏览器', self.services['workflow_browser'])
        
        # 测试导入服务
        results['import_service'] = self.test_service('工作流导入服务', self.services['import_service'], '/docs')
        
        # 测试 Gemini Agent
        results['gemini_agent'] = self.test_service('Gemini AI 员工', self.services['gemini_agent'], '/health')
        
        return results
    
    def test_gemini_agent_features(self):
        """测试 Gemini Agent 功能"""
        print("\n测试 Gemini AI 员工功能...")
        print("-" * 60)
        
        try:
            # 获取员工列表
            response = requests.get(f'{self.services["gemini_agent"]}/agents', timeout=5)
            
            if response.status_code == 200:
                agents = response.json().get('agents', [])
                print(f"✅ 可用 AI 员工: {len(agents)} 个")
                
                for agent in agents[:5]:  # 显示前5个
                    print(f"   - {agent.get('name')} ({agent.get('role')}): {agent.get('description')}")
                
                return True
            else:
                print(f"❌ 获取员工列表失败: HTTP {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            return False
    
    def test_agent_call(self):
        """测试调用 AI 员工"""
        print("\n测试 AI 员工调用...")
        print("-" * 60)
        
        try:
            # 测试热点分析师
            response = requests.post(
                f'{self.services["gemini_agent"]}/agent',
                json={
                    "role": "hotspot",
                    "user_input": "分析一下最近的 AI 技术趋势"
                },
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    print(f"✅ AI 员工调用成功")
                    print(f"   角色: {data.get('role_name')}")
                    print(f"   模型: {data.get('model')}")
                    print(f"   回复: {data.get('text', '')[:100]}...")
                    return True
                else:
                    print(f"❌ 调用失败: {data.get('error')}")
                    return False
            else:
                print(f"❌ API 返回错误: HTTP {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            return False
    
    def test_import_service(self):
        """测试工作流导入服务"""
        print("\n测试工作流导入服务...")
        print("-" * 60)
        
        try:
            # 检查 n8n 状态
            response = requests.get(f'{self.services["import_service"]}/api/n8n-status', timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 导入服务正常")
                print(f"   n8n 状态: {data.get('status', 'unknown')}")
                return True
            else:
                print(f"❌ 服务返回错误: HTTP {response.status_code}")
                return False
        
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            return False
    
    def generate_report(self, service_results, agent_features_ok, agent_call_ok, import_ok):
        """生成测试报告"""
        print("\n" + "=" * 60)
        print("📊 测试报告")
        print("=" * 60)
        
        print("\n1. 服务状态:")
        for service, status in service_results.items():
            icon = "✅" if status else "❌"
            print(f"   {icon} {service}")
        
        print("\n2. Gemini AI 员工:")
        print(f"   员工列表: {'✅ 正常' if agent_features_ok else '❌ 异常'}")
        print(f"   员工调用: {'✅ 正常' if agent_call_ok else '❌ 异常'}")
        
        print("\n3. 工作流导入:")
        print(f"   导入服务: {'✅ 正常' if import_ok else '❌ 异常'}")
        
        # 总体评估
        print("\n" + "=" * 60)
        
        all_ok = (
            all(service_results.values()) and
            agent_features_ok and
            agent_call_ok and
            import_ok
        )
        
        if all_ok:
            print("✅ 所有服务正常运行！")
            print("\n可用功能:")
            print("   1. n8n 工作流编辑器: http://localhost:5679")
            print("   2. 工作流浏览器: http://localhost:8000")
            print("   3. AI 员工服务: http://localhost:8010")
            print("   4. API 文档: http://localhost:8010/docs")
        else:
            failed_count = sum(1 for v in service_results.values() if not v)
            failed_count += (0 if agent_features_ok else 1)
            failed_count += (0 if agent_call_ok else 1)
            failed_count += (0 if import_ok else 1)
            
            print(f"⚠️  {failed_count} 个服务/功能异常")
            print("\n建议:")
            print("   1. 检查 Docker 容器状态: docker ps")
            print("   2. 查看服务日志: docker logs <container_name>")
            print("   3. 重启服务: docker restart <container_name>")
        
        print("=" * 60)
        
        # 保存报告
        report_data = {
            'services': service_results,
            'gemini_agent': {
                'features': agent_features_ok,
                'call': agent_call_ok
            },
            'import_service': import_ok,
            'all_ok': all_ok
        }
        
        with open('n8n_ai_services_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 详细报告已保存到: n8n_ai_services_report.json")
    
    def run_all_tests(self):
        """运行所有测试"""
        # 1. 测试服务状态
        service_results = self.test_all_services()
        
        # 2. 测试 Gemini Agent 功能
        agent_features_ok = self.test_gemini_agent_features()
        
        # 3. 测试 AI 员工调用
        agent_call_ok = self.test_agent_call()
        
        # 4. 测试导入服务
        import_ok = self.test_import_service()
        
        # 5. 生成报告
        self.generate_report(service_results, agent_features_ok, agent_call_ok, import_ok)


def main():
    """主函数"""
    tester = N8nAIServiceTester()
    tester.run_all_tests()


if __name__ == '__main__':
    main()

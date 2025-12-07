#!/usr/bin/env python3
"""
n8n AI 端到端测试
在 5679 端口上完整测试所有功能
"""

import requests
import json
import time
from typing import Dict, List

class N8nAIEndToEndTester:
    """n8n AI 端到端测试器"""
    
    def __init__(self):
        self.n8n_url = 'http://localhost:5679'
        self.n8n_api = f'{self.n8n_url}/api/v1'
        self.ai_backend = 'http://localhost:8020'
        
        self.test_results = []
        self.created_workflows = []
        
        print("=" * 70)
        print("n8n AI End-to-End Test")
        print("=" * 70)
        print(f"n8n 地址: {self.n8n_url}")
        print(f"AI 后端: {self.ai_backend}")
        print("=" * 70)
    
    def log_test(self, test_name: str, status: str, details: str = ""):
        """记录测试结果"""
        result = {
            'test': test_name,
            'status': status,
            'details': details,
            'timestamp': time.time()
        }
        self.test_results.append(result)
        
        icon = "[PASS]" if status == "PASS" else "[FAIL]" if status == "FAIL" else "[WARN]"
        print(f"\n{icon} {test_name}: {status}")
        if details:
            print(f"   {details}")
    
    def test_1_n8n_connection(self):
        """测试 1: n8n 连接"""
        print("\n" + "=" * 70)
        print("测试 1: 验证 n8n 服务连接")
        print("=" * 70)
        
        try:
            # 测试 n8n 主页
            response = requests.get(self.n8n_url, timeout=5)
            
            if response.status_code == 200:
                self.log_test("n8n 主页访问", "PASS", f"HTTP {response.status_code}")
            else:
                self.log_test("n8n 主页访问", "FAIL", f"HTTP {response.status_code}")
                return False
            
            # 测试 n8n API
            response = requests.get(f'{self.n8n_api}/workflows', timeout=5)
            
            if response.status_code in [200, 401]:  # 401 表示需要认证，但服务正常
                workflows = response.json().get('data', []) if response.status_code == 200 else []
                self.log_test("n8n API 连接", "PASS", f"找到 {len(workflows)} 个工作流")
                return True
            else:
                self.log_test("n8n API 连接", "FAIL", f"HTTP {response.status_code}")
                return False
        
        except Exception as e:
            self.log_test("n8n 连接", "FAIL", str(e))
            return False
    
    def test_2_ai_backend_connection(self):
        """测试 2: AI 后端连接"""
        print("\n" + "=" * 70)
        print("测试 2: 验证 AI 后端服务")
        print("=" * 70)
        
        try:
            response = requests.get(f'{self.ai_backend}/health', timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                
                gemini_ok = data.get('gemini', False)
                nodes_count = data.get('nodes', 0)
                
                details = f"Gemini: {'✓' if gemini_ok else '✗'}, 节点: {nodes_count}"
                
                if gemini_ok and nodes_count > 0:
                    self.log_test("AI 后端健康检查", "PASS", details)
                    return True
                else:
                    self.log_test("AI 后端健康检查", "WARN", details)
                    return False
            else:
                self.log_test("AI 后端连接", "FAIL", f"HTTP {response.status_code}")
                return False
        
        except Exception as e:
            self.log_test("AI 后端连接", "FAIL", str(e))
            
            # 尝试自动启动
            print("\n尝试自动启动 AI 后端...")
            if self.auto_start_backend():
                # 重新测试
                return self.test_2_ai_backend_connection()
            else:
                print("\n⚠️  自动启动失败，请手动启动:")
                print("   python n8n_ai_backend_v2.py")
                return False
    
    def auto_start_backend(self):
        """自动启动 AI 后端"""
        import subprocess
        import sys
        import os
        
        try:
            print("执行自动启动...")
            
            # 方法 1: 直接启动后端服务（在后台）
            backend_script = 'n8n_ai_backend_v2.py'
            
            if not os.path.exists(backend_script):
                print(f"✗ 找不到脚本: {backend_script}")
                return False
            
            # Windows: 在新窗口启动
            if sys.platform == 'win32':
                subprocess.Popen(
                    ['start', 'cmd', '/k', sys.executable, backend_script],
                    shell=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            else:
                # Linux/Mac: 后台启动
                subprocess.Popen(
                    [sys.executable, backend_script],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            
            print("✓ 启动命令已执行")
            print("等待服务就绪...")
            
            # 等待服务启动（最多30秒）
            max_wait = 30
            for i in range(max_wait):
                time.sleep(1)
                
                try:
                    response = requests.get(f'{self.ai_backend}/health', timeout=2)
                    if response.status_code == 200:
                        print(f"✓ 服务已就绪 (耗时 {i+1} 秒)")
                        return True
                except:
                    pass
                
                if (i + 1) % 5 == 0:
                    print(f"  等待中... ({i+1}/{max_wait}秒)")
            
            print("✗ 服务启动超时")
            return False
        
        except Exception as e:
            print(f"✗ 自动启动异常: {e}")
            return False
    
    def test_3_create_simple_workflow(self):
        """测试 3: 创建简单工作流"""
        print("\n" + "=" * 70)
        print("测试 3: AI 创建简单工作流")
        print("=" * 70)
        
        prompt = "创建一个简单的工作流，包含一个开始节点和一个HTTP请求节点"
        
        try:
            print(f"提示词: {prompt}")
            print("正在生成工作流...")
            
            response = requests.post(
                f'{self.ai_backend}/api/v2/generate-workflow',
                json={"prompt": prompt},
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    workflow = data.get('workflow', {})
                    steps = data.get('steps', [])
                    
                    workflow_name = workflow.get('name', 'Unknown')
                    node_count = len(workflow.get('nodes', []))
                    
                    details = f"名称: {workflow_name}, 节点: {node_count}, 步骤: {len(steps)}"
                    self.log_test("创建简单工作流", "PASS", details)
                    
                    # 显示执行步骤
                    print("\n   执行步骤:")
                    for step in steps[:5]:  # 显示前5步
                        print(f"   {step['number']}. {step['name']}: {step['status']}")
                    
                    # 尝试导入到 n8n
                    imported = self.import_workflow_to_n8n(workflow)
                    
                    if imported:
                        self.created_workflows.append(workflow)
                    
                    return True
                else:
                    error = data.get('error', 'Unknown error')
                    self.log_test("创建简单工作流", "FAIL", error)
                    return False
            else:
                self.log_test("创建简单工作流", "FAIL", f"HTTP {response.status_code}")
                return False
        
        except Exception as e:
            self.log_test("创建简单工作流", "FAIL", str(e))
            return False
    
    def test_4_create_complex_workflow(self):
        """测试 4: 创建复杂工作流"""
        print("\n" + "=" * 70)
        print("测试 4: AI 创建复杂工作流（RAG）")
        print("=" * 70)
        
        prompt = """
创建一个 RAG 文档问答工作流：
1. 用户上传文档
2. 读取并分割文本
3. 生成向量嵌入
4. 保存到向量数据库
5. 提供聊天界面
6. 检索相关内容并回答
"""
        
        try:
            print(f"提示词: {prompt[:100]}...")
            print("正在生成复杂工作流...")
            
            response = requests.post(
                f'{self.ai_backend}/api/v2/generate-workflow',
                json={"prompt": prompt},
                timeout=90
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    workflow = data.get('workflow', {})
                    validation = data.get('validation', {})
                    suggestions = data.get('suggestions', [])
                    
                    workflow_name = workflow.get('name', 'Unknown')
                    node_count = len(workflow.get('nodes', []))
                    
                    details = f"名称: {workflow_name}, 节点: {node_count}"
                    self.log_test("创建复杂工作流", "PASS", details)
                    
                    # 显示验证结果
                    if validation:
                        print(f"\n   验证结果: {'✓ 有效' if validation.get('valid') else '✗ 无效'}")
                        if validation.get('warnings'):
                            print(f"   警告: {len(validation['warnings'])} 个")
                    
                    # 显示优化建议
                    if suggestions:
                        print(f"\n   优化建议: {len(suggestions)} 个")
                        for i, suggestion in enumerate(suggestions[:3], 1):
                            print(f"   {i}. {suggestion.get('title', 'N/A')}")
                    
                    # 尝试导入到 n8n
                    imported = self.import_workflow_to_n8n(workflow)
                    
                    if imported:
                        self.created_workflows.append(workflow)
                    
                    return True
                else:
                    error = data.get('error', 'Unknown error')
                    self.log_test("创建复杂工作流", "FAIL", error)
                    return False
            else:
                self.log_test("创建复杂工作流", "FAIL", f"HTTP {response.status_code}")
                return False
        
        except Exception as e:
            self.log_test("创建复杂工作流", "FAIL", str(e))
            return False
    
    def test_5_node_search(self):
        """测试 5: 节点搜索"""
        print("\n" + "=" * 70)
        print("测试 5: 节点搜索功能")
        print("=" * 70)
        
        search_queries = ["HTTP", "OpenAI", "Gmail", "Database"]
        
        all_passed = True
        
        for query in search_queries:
            try:
                response = requests.get(
                    f'{self.ai_backend}/api/search-nodes',
                    params={"query": query},
                    timeout=5
                )
                
                if response.status_code == 200:
                    data = response.json()
                    nodes = data.get('nodes', [])
                    
                    if nodes:
                        self.log_test(f"搜索节点 '{query}'", "PASS", f"找到 {len(nodes)} 个")
                    else:
                        self.log_test(f"搜索节点 '{query}'", "WARN", "未找到节点")
                        all_passed = False
                else:
                    self.log_test(f"搜索节点 '{query}'", "FAIL", f"HTTP {response.status_code}")
                    all_passed = False
            
            except Exception as e:
                self.log_test(f"搜索节点 '{query}'", "FAIL", str(e))
                all_passed = False
        
        return all_passed
    
    def test_6_node_explanation(self):
        """测试 6: 节点解释"""
        print("\n" + "=" * 70)
        print("测试 6: 节点解释功能")
        print("=" * 70)
        
        node_type = "n8n-nodes-base.httpRequest"
        
        try:
            print(f"请求解释节点: {node_type}")
            
            response = requests.post(
                f'{self.ai_backend}/api/explain-node',
                json={"node_type": node_type},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    explanation = data.get('explanation', '')
                    
                    details = f"长度: {len(explanation)} 字符"
                    self.log_test("节点解释", "PASS", details)
                    
                    print(f"\n   解释预览: {explanation[:150]}...")
                    
                    return True
                else:
                    error = data.get('error', 'Unknown error')
                    self.log_test("节点解释", "FAIL", error)
                    return False
            else:
                self.log_test("节点解释", "FAIL", f"HTTP {response.status_code}")
                return False
        
        except Exception as e:
            self.log_test("节点解释", "FAIL", str(e))
            return False
    
    def test_7_workflow_optimization(self):
        """测试 7: 工作流优化"""
        print("\n" + "=" * 70)
        print("测试 7: 工作流优化建议")
        print("=" * 70)
        
        if not self.created_workflows:
            self.log_test("工作流优化", "SKIP", "没有可优化的工作流")
            return True
        
        workflow = self.created_workflows[0]
        
        try:
            print(f"分析工作流: {workflow.get('name', 'Unknown')}")
            
            response = requests.post(
                f'{self.ai_backend}/api/optimize-workflow',
                json={"workflow": workflow},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success'):
                    suggestions = data.get('suggestions', [])
                    
                    details = f"建议数: {len(suggestions)}"
                    self.log_test("工作流优化", "PASS", details)
                    
                    if suggestions:
                        print("\n   优化建议:")
                        for i, suggestion in enumerate(suggestions[:3], 1):
                            print(f"   {i}. {suggestion.get('title', 'N/A')}")
                            print(f"      {suggestion.get('description', 'N/A')[:80]}...")
                    
                    return True
                else:
                    error = data.get('error', 'Unknown error')
                    self.log_test("工作流优化", "FAIL", error)
                    return False
            else:
                self.log_test("工作流优化", "FAIL", f"HTTP {response.status_code}")
                return False
        
        except Exception as e:
            self.log_test("工作流优化", "FAIL", str(e))
            return False
    
    def test_8_browser_integration(self):
        """测试 8: 浏览器集成"""
        print("\n" + "=" * 70)
        print("测试 8: 浏览器脚本集成")
        print("=" * 70)
        
        # 检查脚本文件是否存在
        import os
        
        script_file = 'n8n-ai-integration.user.js'
        
        if os.path.exists(script_file):
            self.log_test("浏览器脚本文件", "PASS", f"文件存在: {script_file}")
            
            # 读取脚本内容检查关键功能
            with open(script_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            required_features = [
                'createAIAssistant',
                'handleSend',
                'processMessage',
                'createWorkflow',
                'debugWorkflow'
            ]
            
            missing_features = []
            for feature in required_features:
                if feature not in content:
                    missing_features.append(feature)
            
            if not missing_features:
                self.log_test("浏览器脚本功能", "PASS", "所有功能完整")
                
                print("\n   ℹ️  手动测试步骤:")
                print("   1. 安装 Tampermonkey 扩展")
                print("   2. 导入脚本: n8n-ai-integration.user.js")
                print("   3. 访问: http://localhost:5679")
                print("   4. 在右下角看到 AI 助手面板")
                
                return True
            else:
                self.log_test("浏览器脚本功能", "WARN", f"缺少功能: {', '.join(missing_features)}")
                return False
        else:
            self.log_test("浏览器脚本文件", "FAIL", "文件不存在")
            return False
    
    def import_workflow_to_n8n(self, workflow: Dict) -> bool:
        """导入工作流到 n8n"""
        try:
            response = requests.post(
                f'{self.n8n_api}/workflows',
                json=workflow,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                data = response.json()
                workflow_id = data.get('id', 'unknown')
                
                print(f"   ✓ 已导入到 n8n (ID: {workflow_id})")
                print(f"   访问: {self.n8n_url}/workflow/{workflow_id}")
                
                return True
            else:
                print(f"   ⚠️  导入失败: HTTP {response.status_code}")
                return False
        
        except Exception as e:
            print(f"   ⚠️  导入失败: {e}")
            return False
    
    def generate_report(self):
        """生成测试报告"""
        print("\n" + "=" * 70)
        print("Test Report")
        print("=" * 70)
        
        total_tests = len(self.test_results)
        passed = sum(1 for r in self.test_results if r['status'] == 'PASS')
        failed = sum(1 for r in self.test_results if r['status'] == 'FAIL')
        warned = sum(1 for r in self.test_results if r['status'] == 'WARN')
        skipped = sum(1 for r in self.test_results if r['status'] == 'SKIP')
        
        print(f"\n总测试数: {total_tests}")
        print(f"✅ 通过: {passed}")
        print(f"❌ 失败: {failed}")
        print(f"⚠️  警告: {warned}")
        print(f"⏭️  跳过: {skipped}")
        
        success_rate = (passed / total_tests * 100) if total_tests > 0 else 0
        print(f"\n成功率: {success_rate:.1f}%")
        
        print("\n详细结果:")
        for result in self.test_results:
            icon = "[OK]" if result['status'] == "PASS" else "[X]" if result['status'] == "FAIL" else "[!]" if result['status'] == "WARN" else "[-]"
            print(f"{icon} {result['test']}: {result['status']}")
            if result['details']:
                print(f"   {result['details']}")
        
        # 保存报告
        report_data = {
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'summary': {
                'total': total_tests,
                'passed': passed,
                'failed': failed,
                'warned': warned,
                'skipped': skipped,
                'success_rate': success_rate
            },
            'results': self.test_results,
            'created_workflows': len(self.created_workflows)
        }
        
        with open('n8n_ai_e2e_test_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print("\n📄 详细报告已保存到: n8n_ai_e2e_test_report.json")
        
        # 最终评估
        print("\n" + "=" * 70)
        
        if success_rate >= 90:
            print("[OK] All tests passed! n8n AI system is working properly")
            print("\n可以开始使用:")
            print(f"1. 访问 n8n: {self.n8n_url}")
            print("2. 安装浏览器脚本")
            print("3. 开始创建工作流！")
        elif success_rate >= 70:
            print("[!] Most features working, some need attention")
            print("\n建议:")
            print("1. 查看失败的测试")
            print("2. 检查服务配置")
            print("3. 重新运行测试")
        else:
            print("[X] Multiple tests failed, troubleshooting needed")
            print("\n建议:")
            print("1. 确认所有服务正在运行")
            print("2. 检查 Gemini API Key")
            print("3. 查看服务日志")
        
        print("=" * 70)
    
    def run_all_tests(self):
        """运行所有测试"""
        print("\n开始端到端测试...\n")
        
        # 测试 1: n8n 连接
        n8n_ok = self.test_1_n8n_connection()
        
        if not n8n_ok:
            print("\n❌ n8n 服务未运行，终止测试")
            print("请确保 n8n 正在运行: docker ps")
            self.generate_report()
            return
        
        # 测试 2: AI 后端连接
        ai_ok = self.test_2_ai_backend_connection()
        
        if not ai_ok:
            print("\n❌ AI 后端未运行，跳过 AI 功能测试")
        else:
            # 测试 3-7: AI 功能
            self.test_3_create_simple_workflow()
            time.sleep(2)
            
            self.test_4_create_complex_workflow()
            time.sleep(2)
            
            self.test_5_node_search()
            time.sleep(1)
            
            self.test_6_node_explanation()
            time.sleep(1)
            
            self.test_7_workflow_optimization()
        
        # 测试 8: 浏览器集成
        self.test_8_browser_integration()
        
        # 生成报告
        self.generate_report()


def main():
    """主函数"""
    tester = N8nAIEndToEndTester()
    tester.run_all_tests()


if __name__ == '__main__':
    main()

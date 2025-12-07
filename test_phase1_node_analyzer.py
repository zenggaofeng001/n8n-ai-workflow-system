"""
Phase 1.1 节点分析器测试脚本
"""

import requests
import json

API_URL = "http://localhost:8011"

def test_analyze_single_node():
    """测试单节点分析"""
    print("\n" + "="*60)
    print("测试1: 分析单个节点")
    print("="*60)
    
    # 测试用例：HTTP Request节点
    test_node = {
        "name": "HTTP Request",
        "type": "n8n-nodes-base.httpRequest",
        "parameters": {
            "url": "https://api.example.com/data",
            "method": "GET"
        },
        "position": [450, 300]
    }
    
    workflow_context = {
        "workflow_name": "测试工作流",
        "total_nodes": 3
    }
    
    try:
        response = requests.post(
            f"{API_URL}/ai/analyze-node",
            json={
                "node": test_node,
                "workflow_context": workflow_context
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            
            print(f"\n✅ 分析成功!")
            print(f"节点: {result.get('node_name')}")
            print(f"健康状态: {result.get('health_status')}")
            print(f"总体得分: {result.get('overall_score')}/100")
            print(f"\n发现问题数: {len(result.get('issues', []))}")
            
            for issue in result.get('issues', []):
                print(f"\n  ⚠️  {issue.get('severity').upper()}: {issue.get('issue_description')}")
                print(f"     参数: {issue.get('parameter')}")
            
            print(f"\n推荐数: {len(result.get('recommendations', []))}")
            for rec in result.get('recommendations', []):
                print(f"\n  💡 {rec.get('priority').upper()}: {rec.get('reason')}")
                print(f"     建议值: {rec.get('suggested_value')}")
            
            return result
        else:
            print(f"❌ 请求失败: {response.status_code}")
            print(response.text)
            return None
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return None

def test_suggest_parameters():
    """测试参数建议"""
    print("\n" + "="*60)
    print("测试2: 参数智能建议")
    print("="*60)
    
    try:
        response = requests.post(
            f"{API_URL}/ai/suggest-parameters",
            json={
                "node_type": "n8n-nodes-base.emailSend",
                "current_params": {},
                "previous_nodes": [
                    {
                        "type": "n8n-nodes-base.httpRequest",
                        "name": "Get Data",
                        "parameters": {"url": "https://api.example.com"}
                    }
                ],
                "user_intent": "发送包含API数据的邮件"
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            
            print(f"\n✅ 参数建议生成成功!")
            print(f"配置质量: {result.get('configuration_quality')}")
            print(f"预估成功率: {result.get('estimated_success_rate', 0) * 100:.1f}%")
            
            print(f"\n推荐参数:")
            for param_name, param_info in result.get('parameters', {}).items():
                print(f"\n  📌 {param_name}")
                print(f"     值: {param_info.get('value')}")
                print(f"     来源: {param_info.get('source')}")
                print(f"     置信度: {param_info.get('confidence', 0) * 100:.1f}%")
                print(f"     理由: {param_info.get('reason')}")
            
            missing = result.get('missing_critical_params', [])
            if missing:
                print(f"\n⚠️  缺失关键参数: {', '.join(missing)}")
            
            return result
        else:
            print(f"❌ 请求失败: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return None

def test_analyze_workflow():
    """测试完整工作流分析"""
    print("\n" + "="*60)
    print("测试3: 完整工作流分析")
    print("="*60)
    
    # 测试工作流
    test_workflow = {
        "name": "Email Alert Workflow",
        "nodes": [
            {
                "name": "Start",
                "type": "n8n-nodes-base.start",
                "parameters": {},
                "position": [250, 300]
            },
            {
                "name": "HTTP Request",
                "type": "n8n-nodes-base.httpRequest",
                "parameters": {
                    "url": "https://api.example.com/status"
                },
                "position": [450, 300]
            },
            {
                "name": "Send Email",
                "type": "n8n-nodes-base.emailSend",
                "parameters": {
                    "to": "admin@example.com"
                },
                "position": [650, 300]
            }
        ],
        "connections": {
            "Start": {
                "main": [[{"node": "HTTP Request", "type": "main", "index": 0}]]
            },
            "HTTP Request": {
                "main": [[{"node": "Send Email", "type": "main", "index": 0}]]
            }
        }
    }
    
    try:
        response = requests.post(
            f"{API_URL}/ai/analyze-workflow-nodes",
            json={"workflow": test_workflow},
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            
            print(f"\n✅ 工作流分析完成!")
            print(f"工作流: {result.get('workflow_name')}")
            print(f"整体健康: {result.get('overall_health')}")
            print(f"总节点数: {result.get('total_nodes')}")
            print(f"总问题数: {result.get('total_issues')}")
            
            summary = result.get('summary', {})
            print(f"\n节点统计:")
            print(f"  ✅ 健康: {summary.get('healthy_nodes', 0)}")
            print(f"  ⚠️  警告: {summary.get('warning_nodes', 0)}")
            print(f"  ❌ 错误: {summary.get('error_nodes', 0)}")
            print(f"  📊 平均得分: {summary.get('average_score', 0):.1f}/100")
            
            # 保存详细报告
            with open('workflow_analysis_report.json', 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            
            print(f"\n📄 详细报告已保存到 workflow_analysis_report.json")
            
            return result
        else:
            print(f"❌ 请求失败: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return None

def main():
    print("\n🚀 Phase 1.1 节点分析器测试")
    print("="*60)
    
    # 测试1: 单节点分析
    result1 = test_analyze_single_node()
    
    # 测试2: 参数建议
    result2 = test_suggest_parameters()
    
    # 测试3: 完整工作流分析
    result3 = test_analyze_workflow()
    
    # 总结
    print("\n" + "="*60)
    print("📊 测试总结")
    print("="*60)
    
    tests_passed = sum([
        result1 is not None,
        result2 is not None,
        result3 is not None
    ])
    
    print(f"\n通过率: {tests_passed}/3 ({tests_passed/3*100:.1f}%)")
    
    if tests_passed == 3:
        print("\n✅ 所有测试通过！Phase 1.1 功能正常。")
    else:
        print("\n⚠️  部分测试失败，请检查后端服务。")

if __name__ == "__main__":
    main()

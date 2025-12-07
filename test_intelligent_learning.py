"""
智能学习知识库系统 - 启动测试
测试官方文档抓取和深度节点分析
"""

import requests
import json

API_URL = "http://localhost:8011"

def test_deep_node_analysis():
    """测试深度节点分析（含官方文档抓取）"""
    print("\n" + "="*60)
    print("🧠 测试：深度节点分析（智能学习系统）")
    print("="*60)
    
    # 测试节点：HTTP Request
    test_node = {
        "name": "API请求",
        "type": "n8n-nodes-base.httpRequest",
        "parameters": {
            "url": "https://api.github.com/repos/n8n-io/n8n",
            "method": "GET",
            "authentication": "none"
        },
        "position": [450, 300]
    }
    
    workflow_context = {
        "workflow_name": "GitHub数据获取",
        "purpose": "获取n8n仓库信息",
        "previous_nodes": ["Cron Trigger"],
        "next_nodes": ["数据处理"]
    }
    
    print("\n📊 分析节点: HTTP Request")
    print(f"参数: {json.dumps(test_node['parameters'], indent=2, ensure_ascii=False)}")
    
    try:
        print("\n⏳ 正在进行深度分析...")
        print("  1️⃣ 从543节点库获取基础信息")
        print("  2️⃣ 抓取官方文档 (docs.n8n.io)")
        print("  3️⃣ 查询学习心得")
        print("  4️⃣ AI深度分析配置原理")
        
            print("✅ 深度分析完成!")
            print("="*60)
            
            # 基础信息
            print(f"\n📌 节点类型: {result.get('node_type')}")
            print(f"📊 配置得分: {result.get('configuration_score', 0)}/100")
            print(f"📋 健康状态: {result.get('health_status')}")
            print(f"📖 官方文档: {result.get('official_docs_url')}")
            print(f"🎓 学习数据点: {result.get('learning_data_points', 0)}个案例")
            
            # 官方合规性
            compliance = result.get('official_compliance', '未知')
            print(f"\n✓ 官方文档合规: {compliance}")
            
            # 深度分析
            deep = result.get('deep_analysis', {})
            if deep:
                print("\n🧠 深度分析:")
                
                # 参数目的
                if deep.get('parameter_purpose'):
                    print("\n  📍 参数设置原理:")
                    for param, purpose in deep['parameter_purpose'].items():
                        print(f"     • {param}: {purpose}")
                
                # 业务逻辑
                if deep.get('business_logic'):
                    print(f"\n  💡 业务逻辑分析:")
                    print(f"     {deep['business_logic']}")
                
                # 优化潜力
                if deep.get('optimization_potential'):
                    print(f"\n  🚀 优化潜力:")
                    print(f"     {deep['optimization_potential']}")
            
            # 问题
            issues = result.get('issues', [])
            if issues:
                print(f"\n⚠️  发现 {len(issues)} 个问题:")
                for issue in issues:
                    print(f"     • {issue}")
            
            # 推荐
            recommendations = result.get('recommendations', [])
            if recommendations:
                print(f"\n💡 优化建议 ({len(recommendations)}条):")
                for rec in recommendations:
                    print(f"     • {rec}")
            
            # 学习笔记
            learning = result.get('learning_notes', [])
            if learning:
                print(f"\n📝 学习笔记:")
                for note in learning:
                    print(f"     ✓ {note}")
            
            # 保存完整报告
            with open('deep_analysis_report.json', 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            
            print(f"\n📄 完整报告已保存到: deep_analysis_report.json")
            
            return result
        else:
            print(f"\n❌ 请求失败: {response.status_code}")
            print(response.text[:500])
            return None
            
    except Exception as e:
        print(f"\n❌ 测试异常: {e}")
        import traceback
        traceback.print_exc()
        return None

def test_multiple_nodes():
    """测试多个节点类型"""
    print("\n" + "="*60)
    print("📚 测试：多节点类型分析")
    print("="*60)
    
    test_nodes = [
        {
            "name": "Email发送",
            "type": "n8n-nodes-base.emailSend",
            "parameters": {
                "to": "user@example.com",
                "subject": "测试邮件"
            }
        },
        {
            "name": "定时触发",
            "type": "n8n-nodes-base.cron",
            "parameters": {
                "rule": {"interval": [{"field": "hours", "hoursInterval": 2}]}
            }
        }
    ]
    
    results = []
    for node in test_nodes:
        print(f"\n分析: {node['name']} ({node['type']})")
        
        try:
            response = requests.post(
                f"{API_URL}/ai/analyze-node-deep",
                json={
                    "node": node,
                    "workflow_context": {"test": True}
                },
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"  ✓ 状态: {result.get('health_status')}")
                print(f"  ✓ 得分: {result.get('configuration_score', 0)}/100")
                print(f"  ✓ 文档: {result.get('official_docs_url', '未获取')}")
                results.append(result)
            else:
                print(f"  ✗ 失败: {response.status_code}")
        except Exception as e:
            print(f"  ✗ 异常: {e}")
    
    print(f"\n📊 总计分析: {len(results)}/{len(test_nodes)} 成功")
    return results

def main():
    print("\n" + "="*60)
    print("🚀 智能学习知识库系统 - 启动测试")
    print("="*60)
    print("\n功能测试：")
    print("  1. 官方文档自动抓取")
    print("  2. 543节点库集成")
    print("  3. 学习心得记录")
    print("  4. AI深度分析")
    print("  5. 配置原理解析")
    
    # 测试1：深度节点分析
    result1 = test_deep_node_analysis()
    
    # 等待
    import time
    time.sleep(2)
    
    # 测试2：多节点分析
    result2 = test_multiple_nodes()
    
    # 总结
    print("\n" + "="*60)
    print("📊 测试总结")
    print("="*60)
    
    success_count = sum([result1 is not None, len(result2) > 0])
    
    print(f"\n通过测试: {success_count}/2")
    
    if success_count == 2:
        print("\n✅ 智能学习系统正常运行！")
        print("\n🎓 系统能力：")
        print("  ✓ 自动抓取官方文档")
        print("  ✓ 理解参数设置原理")
        print("  ✓ 分析业务逻辑")
        print("  ✓ 记录学习心得")
        print("  ✓ 提供深度洞察")
    else:
        print("\n⚠️  部分测试失败，请检查日志")

if __name__ == "__main__":
    main()

"""
Gemini vs DeepSeek 效果对比测试脚本
"""

import requests
import json
import time

API_URL = "http://localhost:8011"

def test_workflow_generation(prompt, provider):
    """测试工作流生成"""
    print(f"\n{'='*60}")
    print(f"测试提供商: {provider.upper()}")
    print(f"测试任务: {prompt}")
    print(f"{'='*60}\n")
    
    try:
        start_time = time.time()
        
        response = requests.post(
            f"{API_URL}/ai/generate-stream",
            json={"prompt": prompt, "provider": provider},
            timeout=60
        )
        
        elapsed_time = time.time() - start_time
        
        if response.status_code == 200:
            data = response.json()
            workflow = data.get('workflow', {})
            
            print(f"✅ 生成成功 (耗时: {elapsed_time:.2f}秒)")
            print(f"📌 工作流名称: {workflow.get('name', 'N/A')}")
            print(f"📊 节点数量: {len(workflow.get('nodes', []))}")
            print(f"🔗 连接数量: {len(workflow.get('connections', {}))}")
            
            # 显示节点类型
            nodes = workflow.get('nodes', [])
            if nodes:
                print(f"\n节点列表:")
                for i, node in enumerate(nodes, 1):
                    print(f"  {i}. {node.get('name', 'N/A')} ({node.get('type', 'N/A')})")
            
            return {
                "success": True,
                "provider": provider,
                "time": elapsed_time,
                "nodes_count": len(nodes),
                "workflow": workflow
            }
        else:
            print(f"❌ 生成失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return {
                "success": False,
                "provider": provider,
                "error": response.text
            }
            
    except Exception as e:
        print(f"❌ 请求异常: {e}")
        return {
            "success": False,
            "provider": provider,
            "error": str(e)
        }

def compare_results(results):
    """对比测试结果"""
    print(f"\n{'='*60}")
    print("📊 对比报告")
    print(f"{'='*60}\n")
    
    for result in results:
        if result['success']:
            print(f"✅ {result['provider'].upper()}")
            print(f"   ⏱️  响应时间: {result['time']:.2f}秒")
            print(f"   📊 节点数量: {result['nodes_count']}")
        else:
            print(f"❌ {result['provider'].upper()}")
            print(f"   错误: {result.get('error', 'Unknown')}")
        print()

def main():
    """主测试函数"""
    print("🚀 开始 Gemini vs DeepSeek 效果对比测试\n")
    
    # 测试用例
    test_cases = [
        "创建一个每小时从API获取天气数据的工作流",
        "创建一个接收Webhook并发送邮件通知的工作流",
        "创建一个定时检查网站状态并记录日志的工作流"
    ]
    
    all_results = []
    
    for i, prompt in enumerate(test_cases, 1):
        print(f"\n🧪 测试用例 {i}/{len(test_cases)}")
        print(f"{'='*60}")
        
        # 测试 Gemini
        gemini_result = test_workflow_generation(prompt, "gemini")
        time.sleep(2)  # 避免API限流
        
        # 测试 DeepSeek
        deepseek_result = test_workflow_generation(prompt, "deepseek")
        time.sleep(2)
        
        all_results.append({
            "prompt": prompt,
            "gemini": gemini_result,
            "deepseek": deepseek_result
        })
    
    # 总结对比
    print(f"\n{'='*60}")
    print("📈 总体对比")
    print(f"{'='*60}\n")
    
    gemini_success = sum(1 for r in all_results if r['gemini']['success'])
    deepseek_success = sum(1 for r in all_results if r['deepseek']['success'])
    
    print(f"Gemini 成功率: {gemini_success}/{len(test_cases)} ({gemini_success/len(test_cases)*100:.1f}%)")
    print(f"DeepSeek 成功率: {deepseek_success}/{len(test_cases)} ({deepseek_success/len(test_cases)*100:.1f}%)")
    
    if gemini_success > 0:
        avg_gemini_time = sum(r['gemini']['time'] for r in all_results if r['gemini']['success']) / gemini_success
        print(f"Gemini 平均响应时间: {avg_gemini_time:.2f}秒")
    
    if deepseek_success > 0:
        avg_deepseek_time = sum(r['deepseek']['time'] for r in all_results if r['deepseek']['success']) / deepseek_success
        print(f"DeepSeek 平均响应时间: {avg_deepseek_time:.2f}秒")
    
    # 保存详细结果
    with open('comparison_results.json', 'w', encoding='utf-8') as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 详细结果已保存到 comparison_results.json")

if __name__ == "__main__":
    main()

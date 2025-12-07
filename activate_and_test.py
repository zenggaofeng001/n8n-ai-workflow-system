"""
激活工作流并测试
"""

import requests
import json
import time

class WorkflowTester:
    def __init__(self):
        self.n8n_url = "http://localhost:5679"
        self.api_url = f"{self.n8n_url}/api/v1"
        self.api_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MDAzNDI2fQ.E9ob5aI9mXiVm8W54wUAxLaJMqqkDc2Po0fv08tiU04"
        
        self.headers = {
            'Content-Type': 'application/json',
            'X-N8N-API-KEY': self.api_key
        }
    
    def activate_workflow(self, workflow_id):
        """激活工作流"""
        print(f"激活工作流: {workflow_id}")
        
        try:
            # 先获取工作流
            response = requests.get(
                f"{self.api_url}/workflows/{workflow_id}",
                headers=self.headers,
                timeout=5
            )
            
            if response.status_code == 200:
                workflow = response.json()
                
                # 设置为激活状态
                workflow['active'] = True
                
                # 更新工作流
                response = requests.patch(
                    f"{self.api_url}/workflows/{workflow_id}",
                    headers=self.headers,
                    json=workflow,
                    timeout=10
                )
                
                if response.status_code == 200:
                    print(f"✅ 工作流已激活")
                    return True
                else:
                    print(f"❌ 激活失败: {response.status_code}")
                    return False
            else:
                print(f"❌ 获取工作流失败: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ 激活失败: {e}")
            return False
    
    def test_article_scraper(self, webhook_url, test_url):
        """测试文章抓取"""
        print(f"\n测试文章抓取:")
        print(f"  目标: {test_url}")
        print(f"  Webhook: {webhook_url}")
        
        try:
            print(f"\n发送请求...")
            response = requests.post(
                webhook_url,
                json={"url": test_url},
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                
                print(f"\n✅ 抓取成功!")
                print(f"\n提取的信息:")
                print(f"  标题: {result.get('title', 'N/A')}")
                print(f"  作者: {result.get('author', 'N/A')}")
                print(f"  日期: {result.get('date', 'N/A')}")
                print(f"  字数: {result.get('word_count', 0)}")
                
                if 'ai_summary' in result:
                    print(f"\n  AI 总结:")
                    summary = result['ai_summary']
                    if len(summary) > 300:
                        print(f"  {summary[:300]}...")
                    else:
                        print(f"  {summary}")
                
                # 保存结果
                with open('article_scrape_result.json', 'w', encoding='utf-8') as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)
                
                print(f"\n完整结果已保存: article_scrape_result.json")
                return True
            else:
                print(f"\n❌ 抓取失败: {response.status_code}")
                print(f"  响应: {response.text[:200]}")
                return False
                
        except Exception as e:
            print(f"\n❌ 抓取失败: {e}")
            return False
    
    def run(self):
        """运行测试"""
        print("="*60)
        print("文章抓取工作流测试")
        print("="*60)
        
        # 最新创建的工作流 ID
        workflow_id = "ewJ6dq7hMw6ZwnA1"
        webhook_url = f"{self.n8n_url}/webhook/scrape-article"
        
        print(f"\n工作流 ID: {workflow_id}")
        print(f"Webhook URL: {webhook_url}")
        
        # 激活工作流
        if self.activate_workflow(workflow_id):
            print(f"\n等待 2 秒让工作流完全激活...")
            time.sleep(2)
            
            # 测试文章抓取
            test_urls = [
                "https://docs.n8n.io/workflows/components/",
                "https://community.n8n.io/",
            ]
            
            print(f"\n选择测试 URL:")
            for i, url in enumerate(test_urls, 1):
                print(f"  {i}. {url}")
            print(f"  3. 自定义 URL")
            
            choice = input(f"\n请选择 (1-3): ").strip()
            
            if choice == '1':
                test_url = test_urls[0]
            elif choice == '2':
                test_url = test_urls[1]
            elif choice == '3':
                test_url = input("输入文章 URL: ").strip()
            else:
                test_url = test_urls[0]
            
            # 执行测试
            success = self.test_article_scraper(webhook_url, test_url)
            
            if success:
                print("\n" + "="*60)
                print("✅ 测试完成!")
                print("="*60)
                print(f"\n工作流已就绪，可以使用:")
                print(f"  1. 在 n8n 中查看: {self.n8n_url}/workflow/{workflow_id}")
                print(f"  2. 通过 API 调用: {webhook_url}")
                print(f"  3. 发送 POST 请求，包含 {{'url': '文章URL'}}")
                print("\n")
        else:
            print("\n❌ 工作流激活失败")


if __name__ == "__main__":
    tester = WorkflowTester()
    tester.run()

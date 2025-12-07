import requests
import json

# 配置
N8N_API_URL = "http://localhost:5679/api/v1"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MTI2NzY4LCJleHAiOjE3Njc2NzU2MDB9.O6eCtdUg-4Ye6sSglHW4RubO6aKNlj_-pm4hzlzxniU"

# 基础工作流结构
base_workflow = {
    "name": "API Test Workflow",
    "nodes": [
        {
            "parameters": {},
            "name": "Start",
            "type": "n8n-nodes-base.start",
            "typeVersion": 1,
            "position": [250, 300]
        }
    ],
    "connections": {}
}

# 测试用例
test_cases = [
    {
        "name": "Case 1: No settings field",
        "payload": base_workflow.copy()
    },
    {
        "name": "Case 2: Empty settings object",
        "payload": {**base_workflow, "settings": {}}
    },
    {
        "name": "Case 3: Default settings",
        "payload": {**base_workflow, "settings": {"saveExecutionProgress": True}}
    }
]

print("🔍 开始验证 n8n API 工作流创建...")
print("=" * 50)

headers = {
    "Content-Type": "application/json",
    "X-N8N-API-KEY": API_KEY
}

for case in test_cases:
    print(f"\n测试: {case['name']}")
    try:
        response = requests.post(
            f"{N8N_API_URL}/workflows",
            headers=headers,
            json=case['payload'],
            timeout=5
        )
        
        if response.status_code == 200:
            print("  ✅ 成功!")
            data = response.json()
            print(f"  ID: {data['id']}")
            # 清理
            requests.delete(f"{N8N_API_URL}/workflows/{data['id']}", headers=headers)
        else:
            print(f"  ❌ 失败: {response.status_code}")
            print(f"  错误: {response.text}")
            
    except Exception as e:
        print(f"  ❌ 请求错误: {e}")

print("\n" + "=" * 50)

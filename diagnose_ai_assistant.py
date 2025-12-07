import requests
import json

print("🔍 AI 助手问题诊断")
print("=" * 60)

# 1. 检查 AI 后端服务
print("\n[1/4] 检查 AI 后端服务...")
try:
    response = requests.get("http://localhost:8010/health", timeout=5)
    if response.status_code == 200:
        print("  ✅ AI 后端服务正常运行")
        data = response.json()
        if 'primary_model' in data:
            print(f"  模型: {data['primary_model']}")
    else:
        print(f"  ❌ AI 后端响应异常: {response.status_code}")
except Exception as e:
    print(f"  ❌ AI 后端无法访问: {e}")

# 2. 测试 AI 聊天功能
print("\n[2/4] 测试 AI 聊天功能...")
try:
    response = requests.post(
        "http://localhost:8010/ai/chat",
        json={"message": "你好", "context": {}, "history": []},
        timeout=10
    )
    if response.status_code == 200:
        data = response.json()
        if 'response' in data:
            print(f"  ✅ AI 聊天正常: {data['response'][:50]}...")
        else:
            print(f"  ❌ 响应格式错误: {data}")
    else:
        print(f"  ❌ AI 聊天失败: {response.status_code}")
        print(f"  错误: {response.text[:200]}")
except Exception as e:
    print(f"  ❌ AI 聊天错误: {e}")

# 3. 测试工作流生成 API
print("\n[3/4] 测试工作流生成...")
try:
    response = requests.post(
        "http://localhost:8010/ai/generate-stream",
        json={"prompt": "创建一个简单的测试工作流"},
        timeout=10
    )
    if response.status_code == 200:
        data = response.json()
        if 'workflow' in data:
            print(f"  ✅ 工作流生成正常")
        else:
            print(f"  ⚠️ 响应中没有 workflow 字段")
    else:
        print(f"  ❌ 工作流生成失败: {response.status_code}")
except Exception as e:
    print(f"  ❌ 工作流生成错误: {e}")

# 4. 检查 n8n API
print("\n[4/4] 检查 n8n API...")
try:
    headers = {"X-N8N-API-KEY": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MTI2NzY4LCJleHAiOjE3Njc2NzU2MDB9.O6eCtdUg-4Ye6sSglHW4RubO6aKNlj_-pm4hzlzxniU"}
    response = requests.get(
        "http://localhost:5679/api/v1/workflows",
        headers=headers,
        timeout=5
    )
    if response.status_code == 200:
        data = response.json()
        print(f"  ✅ n8n API 正常，工作流数: {len(data.get('data', []))}")
    else:
        print(f"  ❌ n8n API 失败: {response.status_code}")
except Exception as e:
    print(f"  ❌ n8n API 错误: {e}")

print("\n" + "=" * 60)
print("诊断完成！")
print("\n💡 请截图并告诉我哪一项失败了。")

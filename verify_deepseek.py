import requests
import json
import time

print("🔍 正在验证 DeepSeek 集成...")
print("=" * 50)

# 等待服务启动
time.sleep(3)

BASE_URL = "http://localhost:8010"

# 1. 检查健康状态
try:
    resp = requests.get(f"{BASE_URL}/health", timeout=5)
    print(f"✅ 服务状态: {resp.status_code}")
except Exception as e:
    print(f"❌ 服务未启动: {e}")
    exit(1)

# 2. 测试 DeepSeek 对话
print("\n[测试 1] AI 对话 (DeepSeek)...")
try:
    payload = {
        "message": "你好，你是谁？请简短回答。",
        "context": {},
        "history": []
    }
    resp = requests.post(f"{BASE_URL}/ai/chat", json=payload, timeout=30)
    if resp.status_code == 200:
        data = resp.json()
        print(f"✅ 响应成功: {data.get('response')}")
    else:
        print(f"❌ 响应失败: {resp.status_code} - {resp.text}")
except Exception as e:
    print(f"❌ 请求错误: {e}")

# 3. 测试工作流生成路由
print("\n[测试 2] 工作流生成路由...")
try:
    # 只检查路由是否存在，不实际生成（节省 Token）
    resp = requests.post(f"{BASE_URL}/ai/generate-stream", json={"prompt": "test"}, timeout=5)
    if resp.status_code != 404:
        print("✅ 路由 /ai/generate-stream 存在")
    else:
        print("❌ 路由仍为 404 (代码未更新)")
except:
    pass

print("\n" + "=" * 50)

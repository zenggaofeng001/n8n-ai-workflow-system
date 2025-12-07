import requests
import json

BASE_URL = "http://localhost:8011"

def test_optimize():
    print("\n🔍 Testing /ai/optimize...")
    workflow = {
        "nodes": [
            {"name": "Start", "type": "n8n-nodes-base.start"},
            {"name": "HTTP Request", "type": "n8n-nodes-base.httpRequest"}
        ],
        "connections": {}
    }
    try:
        response = requests.post(f"{BASE_URL}/ai/optimize", json={"workflow": workflow})
        if response.status_code == 200:
            print("✅ Optimize Success")
            print(response.json().get('suggestions')[:100] + "...")
        else:
            print(f"❌ Optimize Failed: {response.text}")
    except Exception as e:
        print(f"❌ Optimize Exception: {e}")

def test_explain():
    print("\n📖 Testing /ai/explain...")
    node = {
        "name": "HTTP Request",
        "type": "n8n-nodes-base.httpRequest",
        "parameters": {"url": "https://google.com"}
    }
    try:
        response = requests.post(f"{BASE_URL}/ai/explain", json={"node": node})
        if response.status_code == 200:
            print("✅ Explain Success")
            print(response.json().get('explanation')[:100] + "...")
        else:
            print(f"❌ Explain Failed: {response.text}")
    except Exception as e:
        print(f"❌ Explain Exception: {e}")

def test_debug():
    print("\n🐞 Testing /ai/debug...")
    error = "ERROR: 404 Not Found"
    context = "HTTP Request to https://api.example.com/invalid"
    try:
        response = requests.post(f"{BASE_URL}/ai/debug", json={"error": error, "context": context})
        if response.status_code == 200:
            print("✅ Debug Success")
            print(response.json().get('diagnosis')[:100] + "...")
        else:
            print(f"❌ Debug Failed: {response.text}")
    except Exception as e:
        print(f"❌ Debug Exception: {e}")

if __name__ == "__main__":
    test_optimize()
    test_explain()
    test_debug()

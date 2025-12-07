import requests
import json

def test_generate_workflow():
    url = "http://localhost:8011/ai/generate-stream"
    payload = {
        "prompt": "创建一个发送邮件的工作流"
    }
    
    print(f"🚀 Sending request to {url}...")
    try:
        response = requests.post(url, json=payload, timeout=10)
        print(f"✅ Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n📄 Response Data:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
            
            if "workflow" in data:
                print("\n✅ Workflow object found.")
                wf = data["workflow"]
                print(f"   Name: {wf.get('name')}")
                print(f"   Nodes: {len(wf.get('nodes', []))}")
            else:
                print("\n❌ 'workflow' object MISSING in response!")
        else:
            print(f"\n❌ Error: {response.text}")
            
    except Exception as e:
        print(f"\n❌ Exception: {e}")

if __name__ == "__main__":
    test_generate_workflow()

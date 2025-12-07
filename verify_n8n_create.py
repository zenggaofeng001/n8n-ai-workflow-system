import requests
import json
import os

def verify_n8n_creation():
    # 1. Define the workflow payload (simulating what backend returns)
    workflow_payload = {
        "name": "Test Workflow via API",
        "nodes": [
            {
                "parameters": {},
                "name": "Start",
                "type": "n8n-nodes-base.start",
                "typeVersion": 1,
                "position": [250, 300]
            },
            {
                "parameters": {},
                "name": "HTTP Request",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 1,
                "position": [450, 300]
            }
        ],
        "connections": {
            "Start": {
                "main": [[{"node": "HTTP Request", "type": "main", "index": 0}]]
            }
        },
        "settings": {} 
    }

    # 2. Prepare headers (simulate frontend script)
    headers = {
        "Content-Type": "application/json"
    }
    
    # Try to get API key from .env or use the one we know
    api_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MTI2NzY4LCJleHAiOjE3Njc2NzU2MDB9.O6eCtdUg-4Ye6sSglHW4RubO6aKNlj_-pm4hzlzxniU"
    if api_key:
        headers["X-N8N-API-KEY"] = api_key

    print("🚀 Sending POST request to n8n API...")
    try:
        response = requests.post("http://localhost:5679/api/v1/workflows", headers=headers, json=workflow_payload)
        print(f"✅ Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Created Workflow ID: {data.get('id')}")
            print(f"✅ Created Workflow Name: {data.get('name')}")
            
            # 3. Verify the created workflow has nodes
            nodes = data.get('nodes', [])
            print(f"📊 Node Count: {len(nodes)}")
            if len(nodes) == 0:
                print("❌ WARNING: Created workflow has 0 nodes!")
            else:
                print("✅ Workflow has nodes.")
                for node in nodes:
                    print(f"   - {node.get('name')} ({node.get('type')})")
        else:
            print(f"❌ Error: {response.text}")

    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    verify_n8n_creation()

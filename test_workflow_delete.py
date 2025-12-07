import requests
import json

def test_delete_workflow():
    # 1. First create a dummy workflow to delete
    create_url = "http://localhost:5679/api/v1/workflows"
    headers = {
        "Content-Type": "application/json",
        "X-N8N-API-KEY": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MTI2NzY4LCJleHAiOjE3Njc2NzU2MDB9.O6eCtdUg-4Ye6sSglHW4RubO6aKNlj_-pm4hzlzxniU"
    }
    
    payload = {
        "name": "To Be Deleted Workflow",
        "nodes": [{"parameters": {}, "name": "Start", "type": "n8n-nodes-base.start", "typeVersion": 1, "position": [250, 300]}],
        "connections": {},
        "settings": {}
    }
    
    print("🚀 Creating dummy workflow...")
    try:
        response = requests.post(create_url, headers=headers, json=payload)
        if response.status_code == 200:
            workflow_id = response.json().get('id')
            print(f"✅ Created workflow ID: {workflow_id}")
            
            # 2. Now try to delete it
            delete_url = f"http://localhost:5679/api/v1/workflows/{workflow_id}"
            print(f"🗑️ Attempting to delete workflow {workflow_id}...")
            
            del_response = requests.delete(delete_url, headers=headers)
            print(f"Status Code: {del_response.status_code}")
            
            if del_response.status_code == 200:
                print("✅ Deletion successful!")
            else:
                print(f"❌ Deletion failed: {del_response.text}")
                
        else:
            print(f"❌ Failed to create dummy workflow: {response.text}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    test_delete_workflow()

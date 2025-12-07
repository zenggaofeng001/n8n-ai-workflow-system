import requests
import json

print("Testing n8n connection...")
print("="*60)

# Test 1: Basic connection
try:
    response = requests.get("http://localhost:5679", timeout=5)
    print(f"Test 1 - Connection: PASS (Status: {response.status_code})")
except Exception as e:
    print(f"Test 1 - Connection: FAIL ({e})")

# Test 2: API access
try:
    response = requests.get("http://localhost:5679/api/v1/workflows", timeout=5)
    print(f"Test 2 - API Access: Status {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"  Workflows found: {len(data.get('data', []))}")
except Exception as e:
    print(f"Test 2 - API Access: FAIL ({e})")

# Test 3: Load knowledge base
try:
    with open('complete_knowledge_base/official_nodes/nodes_complete.json', 'r', encoding='utf-8') as f:
        nodes = json.load(f)
        print(f"Test 3 - Knowledge Base: PASS ({nodes.get('total_nodes', 0)} nodes)")
except Exception as e:
    print(f"Test 3 - Knowledge Base: FAIL ({e})")

print("="*60)
print("Tests completed!")

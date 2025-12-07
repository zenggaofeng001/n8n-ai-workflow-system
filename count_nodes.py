import json

try:
    with open('nodes-base.json', 'r', encoding='utf-8', errors='ignore') as f:
        data1 = json.load(f)
    print(f"✅ nodes-base: {len(data1)} 个节点")
    
    with open('nodes-langchain.json', 'r', encoding='utf-8', errors='ignore') as f:
        data2 = json.load(f)
    print(f"✅ nodes-langchain: {len(data2)} 个节点")
    
    print(f"\n📊 总计: {len(data1) + len(data2)} 个节点")
    
    # 显示前10个节点名称
    print("\n前10个节点:")
    for i, node in enumerate(data1[:10]):
        print(f"  {i+1}. {node.get('name', 'Unknown')}")
        
except Exception as e:
    print(f"错误: {e}")

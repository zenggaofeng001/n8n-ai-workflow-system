import requests
import re

EMAIL = "zenggaofeng002@gmail.com"
PASSWORD = "Zgfyxb4496273"
N8N_URL = "http://localhost:5679"
SCRIPT_PATH = r"h:\n8ngongzuoliu\n8n-ai-integration.user.js"

print("🔍 正在查找现有 n8n API Keys...")

session = requests.Session()

# Login
login_resp = session.post(
    f"{N8N_URL}/rest/login",
    json={"emailOrLdapLoginId": EMAIL, "password": PASSWORD}
)

if login_resp.status_code != 200:
    print(f"❌ 登录失败")
    exit(1)

print("✅ 登录成功")

# Get existing API keys
keys_resp = session.get(f"{N8N_URL}/rest/me/api-keys")
if keys_resp.status_code == 200:
    keys_data = keys_resp.json().get('data', [])
    
    if not keys_data:
        print("❌ 没有找到现有的 API Keys")
        print("请手动在 n8n 界面创建 API Key")
        exit(1)
    
    print(f"\n找到 {len(keys_data)} 个 API Keys:")
    for key in keys_data:
        print(f"  - {key.get('label', 'Unnamed')}: {key.get('id', 'No ID')[:20]}...")
    
    # Use the first key (or "AI助手" if exists)
    target_key = None
    for key in keys_data:
        if key.get('label') == 'AI助手':
            target_key = key.get('id')
            break
    
    if not target_key and keys_data:
        target_key = keys_data[0].get('id')
    
    if target_key:
        print(f"\n✅ 使用 API Key: {target_key[:20]}...")
        
        # Update Tampermonkey script
        try:
            with open(SCRIPT_PATH, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = re.sub(
                r"(N8N_API_KEY:\s*)['\"].*?['\"]",
                rf"\1'{target_key}'",
                content
            )
            
            with open(SCRIPT_PATH, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
            print(f"✅ 已更新 Tampermonkey 脚本")
            print(f"\n🎉 配置完成！请刷新 Tampermonkey 脚本和 n8n 页面。")
            
        except Exception as e:
            print(f"❌ 更新脚本失败: {e}")
            print(f"\n⚠️ 请手动复制 API Key 到脚本第 25 行:")
            print(f"   N8N_API_KEY: '{target_key}'")
    else:
        print("❌ 无法获取 API Key")

import requests
import re

# n8n 登录信息
EMAIL = "zenggaofeng002@gmail.com"
PASSWORD = "Zgfyxb4496273"
N8N_URL = "http://localhost:5679"
SCRIPT_PATH = r"h:\n8ngongzuoliu\n8n-ai-integration.user.js"

print("🔐 正在生成 n8n API Key...")

session = requests.Session()

# 1. 登录
try:
    login_resp = session.post(
        f"{N8N_URL}/rest/login",
        json={"emailOrLdapLoginId": EMAIL, "password": PASSWORD},
        timeout=10
    )
    
    if login_resp.status_code != 200:
        print(f"❌ 登录失败: {login_resp.text}")
        exit(1)
        
    print("✅ 登录成功")
    
except Exception as e:
    print(f"❌ 连接错误: {e}")
    exit(1)

# 2. 检查现有 API Keys
try:
    keys_resp = session.get(f"{N8N_URL}/rest/me/api-keys", timeout=10)
    if keys_resp.status_code == 200:
        keys = keys_resp.json().get('data', [])
        # 删除名为 "AI助手" 的旧密钥
        for key in keys:
            if key.get('label') == 'AI助手':
                print(f"🗑️ 删除旧的 API Key...")
                session.delete(f"{N8N_URL}/rest/api-keys/{key['id']}")
except Exception as e:
    print(f"⚠️ 检查现有密钥时出错: {e}")

# 3. 创建新 API Key  
try:
    create_resp = session.post(
        f"{N8N_URL}/rest/api-keys",
        json={
            "label": "AI助手",
            "scopes": ["workflow:list", "workflow:create", "workflow:read", "workflow:update", "workflow:delete"],
            "expiresAt": None
        },
        timeout=10
    )
    
    if create_resp.status_code == 200 or create_resp.status_code == 201:
        response_data = create_resp.json()
        api_key = response_data.get('data', {}).get('id')
        if not api_key:
            # Try alternative path
            api_key = response_data.get('apiKey')
        
        if not api_key:
            print(f"❌ 响应中没有 apiKey: {create_resp.text}")
            print(f"Debug - Response data: {response_data}")
            exit(1)
            
        print(f"✅ API Key 生成: {api_key[:15]}...")
        
        # 4. 更新 Tampermonkey 脚本
        try:
            with open(SCRIPT_PATH, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 替换 N8N_API_KEY 的值
            new_content = re.sub(
                r"(N8N_API_KEY:\s*)['\"].*?['\"]",
                rf"\1'{api_key}'",
                content
            )
            
            with open(SCRIPT_PATH, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
            print(f"✅ 已更新 Tampermonkey 脚本")
            print(f"\n🎉 配置完成！请刷新 Tampermonkey 脚本和 n8n 页面。")
            
        except Exception as e:
            print(f"❌ 更新脚本失败: {e}")
            print(f"\n⚠️ 请手动复制 API Key 到脚本第 25 行:")
            print(f"   N8N_API_KEY: '{api_key}'")
    else:
        print(f"❌ 创建失败 ({create_resp.status_code}): {create_resp.text}")
        
except Exception as e:
    print(f"❌ 创建 API Key 失败: {e}")

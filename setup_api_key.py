import requests
import json
import re
import os

# 配置
N8N_URL = "http://localhost:5679"
EMAIL = "zenggaofeng002@gmail.com"
PASSWORD = "Zgfyxb4496273"
SCRIPT_PATH = "h:\\n8ngongzuoliu\\n8n-ai-integration.user.js"

def generate_api_key():
    print(f"🔄 正在连接 n8n ({N8N_URL})...")
    
    session = requests.Session()
    
    # 1. 登录
    try:
        login_resp = session.post(
            f"{N8N_URL}/rest/login",
            json={"emailOrLdapLoginId": EMAIL, "password": PASSWORD}
        )
        
        if login_resp.status_code != 200:
            print(f"❌ 登录失败: {login_resp.text}")
            return None
            
        print("✅ 登录成功！")
        
    except Exception as e:
        print(f"❌ 连接错误: {e}")
        return None

    # 2. 生成 API Key
    try:
        # 先获取现有 key (避免重复创建)
        keys_resp = session.get(f"{N8N_URL}/rest/me/api-keys")
        if keys_resp.status_code == 200:
            keys = keys_resp.json().get('data', [])
            for key in keys:
                if key['name'] == 'AI助手':
                    print("ℹ️ 发现现有的 'AI助手' API Key，将删除并重新创建...")
                    session.delete(f"{N8N_URL}/rest/api-keys/{key['id']}")
        
        # 创建新 Key
        create_resp = session.post(
            f"{N8N_URL}/rest/api-keys",
            json={
                "label": "AI助手",
                "scopes": ["workflow:list", "workflow:create", "workflow:read", "workflow:update", "workflow:delete"],
                "expiresAt": None
            }
        )
        
        if create_resp.status_code == 200:
            api_key = create_resp.json()['apiKey']
            print(f"✅ API Key 生成成功: {api_key}")
            return api_key
        else:
            print(f"❌ 创建 API Key 失败: {create_resp.text}")
            return None
            
    except Exception as e:
        print(f"❌ API 操作错误: {e}")
        return None

def update_script(api_key):
    if not os.path.exists(SCRIPT_PATH):
        print(f"❌ 找不到脚本文件: {SCRIPT_PATH}")
        return False
        
    try:
        with open(SCRIPT_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # 替换 API Key
        new_content = re.sub(
            r"N8N_API_KEY:\s*['\"].*['\"]",
            f"N8N_API_KEY: '{api_key}'",
            content
        )
        
        with open(SCRIPT_PATH, 'w', encoding='utf-8') as f:
            f.write(new_content)
            
        print(f"✅ 脚本已更新: {SCRIPT_PATH}")
        return True
        
    except Exception as e:
        print(f"❌ 更新脚本失败: {e}")
        return False

if __name__ == "__main__":
    print("🚀 开始自动配置 n8n API Key...")
    key = generate_api_key()
    if key:
        if update_script(key):
            print("\n✨ 配置完成！请刷新 Tampermonkey 脚本和 n8n 页面。")
        else:
            print(f"\n⚠️ 获取到了 Key: {key}")
            print("但无法自动更新脚本，请手动复制填入。")
    else:
        print("\n❌ 配置失败，请检查 n8n 是否运行正常。")

import requests
import os
import re

print("🔍 系统健康检查")
print("=" * 50)

# 1. Check Gemini API Key
print("\n[1/5] 检查 Gemini API Key...")
env_path = r"h:\n8ngongzuoliu\.env"
gemini_key = None

if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        for line in f:
            if line.startswith('GEMINI_API_KEY='):
                gemini_key = line.split('=')[1].strip()
                break

if gemini_key:
    print(f"  ✅ Gemini API Key 已配置: {gemini_key[:20]}...")
    
    # Test the key
    try:
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key={gemini_key}",
            json={"contents": [{"parts": [{"text": "Hi"}]}]},
            timeout=10
        )
        if response.status_code == 200 and 'candidates' in response.json():
            print(f"  ✅ Gemini API Key 有效")
        else:
            print(f"  ❌ Gemini API Key 无效: {response.status_code}")
    except Exception as e:
        print(f"  ⚠️ 无法测试 Gemini API (网络问题): {str(e)[:50]}")
else:
    print(f"  ❌ Gemini API Key 未配置")

# 2. Check AI Backend Service
print("\n[2/5] 检查 AI 后端服务...")
try:
    response = requests.get("http://localhost:8010/health", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"  ✅ AI 后端服务运行正常")
        print(f"  模型: {data.get('primary_model', 'Unknown')}")
    else:
        print(f"  ❌ AI 后端响应异常: {response.status_code}")
except Exception as e:
    print(f"  ❌ AI 后端无法访问: {e}")

# 3. Check n8n
print("\n[3/5] 检查 n8n 服务...")
try:
    response = requests.get("http://localhost:5679", timeout=5)
    if response.status_code == 200:
        print(f"  ✅ n8n 服务可访问")
    else:
        print(f"  ⚠️ n8n 响应码: {response.status_code}")
except Exception as e:
    print(f"  ❌ n8n 无法访问: {e}")

# 4. Check Tampermonkey Script Syntax
print("\n[4/5] 检查 Tampermonkey 脚本...")
script_path = r"h:\n8ngongzuoliu\n8n-ai-integration.user.js"

if os.path.exists(script_path):
    with open(script_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for N8N_API_KEY
    api_key_match = re.search(r"N8N_API_KEY:\s*['\"]([^'\"]*)['\"]", content)
    if api_key_match:
        api_key = api_key_match.group(1)
        if api_key:
            print(f"  ✅ N8N_API_KEY 已配置: {api_key[:20]}...")
        else:
            print(f"  ❌ N8N_API_KEY 为空 - 这是导致错误的原因！")
    else:
        print(f"  ❌ 找不到 N8N_API_KEY 配置")
    
    # Check for GEMINI_API
    gemini_api_match = re.search(r"GEMINI_API:\s*['\"]([^'\"]*)['\"]", content)
    if gemini_api_match:
        gemini_api = gemini_api_match.group(1)
        print(f"  ✅ GEMINI_API: {gemini_api}")
    
    # Check for N8N_API
    n8n_api_match = re.search(r"N8N_API:\s*['\"]([^'\"]*)['\"]", content)
    if n8n_api_match:
        n8n_api = n8n_api_match.group(1)
        print(f"  ✅ N8N_API: {n8n_api}")
    
    # Basic syntax check
    if content.count('{') == content.count('}'):
        print(f"  ✅ 括号匹配正常")
    else:
        print(f"  ⚠️ 括号不匹配，可能有语法错误")
else:
    print(f"  ❌ 脚本文件不存在")

# 5. Check .env file
print("\n[5/5] 检查 .env 配置文件...")
if os.path.exists(env_path):
    print(f"  ✅ .env 文件存在")
    with open(env_path, 'r') as f:
        content = f.read()
        print("  内容:")
        for line in content.strip().split('\n'):
            if '=' in line:
                key, value = line.split('=', 1)
                if 'KEY' in key or 'API' in key:
                    print(f"    {key}={value[:20]}...")
                else:
                    print(f"    {line}")
else:
    print(f"  ❌ .env 文件不存在")

print("\n" + "=" * 50)
print("检查完成！")

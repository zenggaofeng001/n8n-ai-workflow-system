import google.generativeai as genai
import os

keys = [
    {"name": "008", "key": "AIzaSyCr5OrKi3y0ayJ04GTIAVkb-HEUUM71MYQ"},
    {"name": "ZGF-N8N", "key": "AQ.Ab8RN6LiGgk-iC1Yr_TTrOeWB3I8yl80nDRsZYVaA4FlcNILqQ"},
    {"name": "Key 3", "key": "AIzaSyCBynng61lIq_vYLWGoFx23Xg4D_GFuznQ"}
]

print("🔍 正在测试 3 个 Gemini API Keys...\n")

for item in keys:
    name = item["name"]
    key = item["key"]
    print(f"🔑 测试 {name} ({key[:8]}...):")
    
    try:
        genai.configure(api_key=key)
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        response = model.generate_content('Reply with OK')
        
        if response.text:
            print(f"   ✅ 有效! 测试通过")
        else:
            print(f"   ❓ 响应为空")
            
    except Exception as e:
        error_msg = str(e)
        if "400" in error_msg:
            print(f"   ❌ 无效 (API Key 格式错误或无效)")
        elif "403" in error_msg:
            print(f"   ❌ 无效 (权限不足或已过期)")
        else:
            print(f"   ❌ 错误: {error_msg[:100]}...")
            
    print("-" * 40)

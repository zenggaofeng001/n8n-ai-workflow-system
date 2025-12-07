import requests
import os

key = "AIzaSyDR3VOJspVQ-tZZJ_7jAQ4UljA3z4VvX1w"

print(f"Testing Gemini API Key: {key[:10]}...")

try:
    response = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key={key}",
        json={"contents": [{"parts": [{"text": "Reply with OK"}]}]},
        timeout=10
    )
    
    if response.status_code == 200:
        data = response.json()
        if 'candidates' in data:
            print(f"✅ VALID! Response: {data['candidates'][0]['content']['parts'][0]['text']}")
            
            # Save to environment
            os.environ['GEMINI_API_KEY'] = key
            print(f"\n✅ API Key configured in environment")
            
            # Save to .env file
            env_path = r"h:\n8ngongzuoliu\.env"
            with open(env_path, 'w') as f:
                f.write(f"GEMINI_API_KEY={key}\n")
                f.write(f"N8N_API_URL=http://localhost:5679/api/v1\n")
            print(f"✅ API Key saved to .env file")
            
            print(f"\n🎉 Configuration complete! Restart AI backend to use new key.")
        else:
            print("❌ Invalid response format")
    else:
        print(f"❌ Invalid - Status {response.status_code}: {response.text}")
        
except Exception as e:
    print(f"❌ Error: {e}")

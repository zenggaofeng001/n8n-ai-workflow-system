import requests
import os
import sys
import subprocess
import time

def check_port(port):
    try:
        response = requests.get(f"http://localhost:{port}", timeout=2)
        return True, response.status_code
    except:
        return False, None

def check_backend():
    print("🔍 1. Checking AI Backend Service (Port 8010)...")
    alive, status = check_port(8010)
    if alive:
        print(f"   ✅ Service is running (Status: {status})")
        try:
            resp = requests.get("http://localhost:8010/health", timeout=2)
            if resp.status_code == 200:
                print("   ✅ Health check passed")
            else:
                print(f"   ⚠️ Health check failed: {resp.status_code}")
        except:
            print("   ⚠️ Health check endpoint failed")
    else:
        print("   ❌ Service is NOT running!")
        # Try to restart?
        # subprocess.Popen(["python", "ai-backend-service.py"])

def check_n8n():
    print("\n🔍 2. Checking n8n (Port 5679)...")
    alive, status = check_port(5679)
    if alive:
        print(f"   ✅ n8n is accessible (Status: {status})")
    else:
        print("   ❌ n8n is NOT accessible!")

def check_deepseek():
    print("\n🔍 3. Checking DeepSeek API Configuration...")
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        # Try to load from .env
        try:
            with open(".env", "r") as f:
                for line in f:
                    if line.startswith("DEEPSEEK_API_KEY="):
                        api_key = line.strip().split("=")[1]
                        break
        except:
            pass
            
    if api_key:
        print("   ✅ API Key found in environment/config")
        # Simple test
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": "Hi"}],
            "max_tokens": 5
        }
        try:
            resp = requests.post("https://api.deepseek.com/chat/completions", headers=headers, json=data, timeout=5)
            if resp.status_code == 200:
                print("   ✅ DeepSeek API connection successful")
            else:
                print(f"   ❌ DeepSeek API returned error: {resp.status_code} - {resp.text}")
        except Exception as e:
            print(f"   ❌ DeepSeek API connection failed: {e}")
    else:
        print("   ❌ DEEPSEEK_API_KEY not found!")

def check_script_syntax():
    print("\n🔍 4. Checking Tampermonkey Script Syntax...")
    script_path = "n8n-ai-integration.user.js"
    if os.path.exists(script_path):
        # Use node to check syntax if available
        try:
            # We can't easily check syntax of a userscript with node because of GM_ functions
            # But we can check for basic parse errors
            # Let's just read the last few lines to check for closure
            with open(script_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                last_lines = lines[-10:]
                print("   Last 10 lines of script:")
                for line in last_lines:
                    print(f"   {line.strip()}")
                
                content = "".join(lines)
                if "})();" in content or "})()" in content:
                     print("   ✅ Script seems to have IIFE closure")
                else:
                     print("   ⚠️ Script might be missing IIFE closure '})();'")
        except Exception as e:
            print(f"   ❌ Error reading script: {e}")
    else:
        print("   ❌ Script file not found!")

if __name__ == "__main__":
    print("🚀 Starting System Deep Scan...\n")
    check_backend()
    check_n8n()
    check_deepseek()
    check_script_syntax()
    print("\n✅ Scan Complete.")

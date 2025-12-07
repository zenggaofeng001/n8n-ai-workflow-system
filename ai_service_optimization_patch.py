"""
AI Backend Service 优化补丁
这个脚本会优化 ai-backend-service.py 中的 call_ai_api 函数
"""

def create_optimized_call_ai_api():
    """返回优化后的 call_ai_api 函数代码"""
    return '''def call_ai_api(prompt: str, timeout: int = 90, max_retries: int = 3) -> str:
    """
    调用 AI API (DeepSeek) - 优化版
    
    Args:
        prompt: AI 提示词
        timeout: 超时时间(秒)，默认90秒
        max_retries: 最大重试次数，默认3次
        
    Returns:
        AI 响应内容
    """
    if not DEEPSEEK_API_KEY:
        logger.warning("⚠️ 未配置 DEEPSEEK_API_KEY，使用模拟响应")
        return simulate_ai_response(prompt)
    
    # 智能重试机制
    for attempt in range(max_retries):
        try:
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
            }
            
            messages = []
            if "用户指令:" in prompt:
                parts = prompt.split("用户指令:")
                system_part = parts[0]
                user_part = parts[1]
                messages.append({"role": "system", "content": system_part})
                messages.append({"role": "user", "content": user_part})
            else:
                messages.append({"role": "user", "content": prompt})

            data = {
                "model": DEEPSEEK_MODEL,
                "messages": messages,
                "temperature": 0.7,
                "stream": False
            }
            
            # 记录请求开始时间
            start_time = time.time()
            logger.info(f"🤖 调用 DeepSeek API (尝试 {attempt + 1}/{max_retries}): {DEEPSEEK_MODEL}")
            
            response = requests.post(
                DEEPSEEK_API_URL,
                headers=headers,
                json=data,
                timeout=timeout
            )
            
            # 记录响应时间
            elapsed_time = time.time() - start_time
            
            if response.status_code == 200:
                result = response.json()
                content = result['choices'][0]['message']['content']
                logger.info(f"✅ DeepSeek 响应成功 (耗时: {elapsed_time:.2f}秒)")
                return content
            else:
                logger.error(f"❌ DeepSeek API 错误: {response.status_code} - {response.text}")
                
                # 如果是速率限制或服务器错误，重试
                if response.status_code in [429, 500, 502, 503, 504] and attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # 指数退避: 1s, 2s, 4s
                    logger.info(f"⏳ 等待 {wait_time} 秒后重试...")
                    time.sleep(wait_time)
                    continue
                else:
                    logger.warning(f"⚠️ 所有重试失败，使用模拟响应")
                    return simulate_ai_response(prompt)
                
        except requests.exceptions.Timeout:
            logger.error(f"⏰ DeepSeek API 超时 ({timeout}秒)")
            if attempt < max_retries - 1:
                logger.info(f"⏳ 重试中... ({attempt + 1}/{max_retries})")
                continue
            else:
                logger.warning(f"⚠️ 超时重试失败，使用模拟响应")
                return simulate_ai_response(prompt)
                
        except Exception as e:
            logger.error(f"❌ 调用 DeepSeek API 失败: {e}")
            if attempt < max_retries - 1:
                logger.info(f"⏳ 重试中... ({attempt + 1}/{max_retries})")
                time.sleep(1)
                continue
            else:
                logger.warning(f"⚠️ 所有重试失败，使用模拟响应")
                return simulate_ai_response(prompt)
    
    # 如果所有重试都失败
    return simulate_ai_response(prompt)
'''

if __name__ == "__main__":
    print("✅ 优化后的 call_ai_api 函数已生成")
    print("\n主要改进:")
    print("1. 超时时间从 60 秒增加到 90 秒")
    print("2. 添加智能重试机制(最多3次)")
    print("3. 指数退避策略(1s, 2s, 4s)")
    print("4. 详细的日志记录和性能监控")
    print("5. 针对不同HTTP状态码的处理策略")

#!/usr/bin/env python3
"""
自动启动 AI 后端服务
用于测试和开发环境
"""

import subprocess
import time
import requests
import sys
import os
from pathlib import Path

class AIBackendAutoStarter:
    """AI 后端自动启动器"""
    
    def __init__(self):
        self.backend_url = 'http://localhost:8020'
        self.backend_script = 'n8n_ai_backend_v2.py'
        self.process = None
        
        print("=" * 60)
        print("AI Backend Auto Starter")
        print("=" * 60)
    
    def check_if_running(self):
        """检查服务是否已经运行"""
        try:
            response = requests.get(f'{self.backend_url}/health', timeout=2)
            if response.status_code == 200:
                print(f"✓ AI 后端已在运行")
                return True
        except:
            pass
        
        return False
    
    def check_dependencies(self):
        """检查依赖"""
        print("\n检查依赖...")
        
        required_packages = ['fastapi', 'uvicorn', 'google-generativeai', 'requests', 'pydantic']
        missing = []
        
        for package in required_packages:
            try:
                __import__(package.replace('-', '_'))
                print(f"  ✓ {package}")
            except ImportError:
                print(f"  ✗ {package} (缺失)")
                missing.append(package)
        
        if missing:
            print(f"\n安装缺失的包...")
            for package in missing:
                print(f"  安装 {package}...")
                subprocess.run([sys.executable, '-m', 'pip', 'install', package], 
                             stdout=subprocess.DEVNULL, 
                             stderr=subprocess.DEVNULL)
            print("✓ 依赖安装完成")
        
        return True
    
    def check_env_vars(self):
        """检查环境变量"""
        print("\n检查环境变量...")
        
        gemini_key = os.getenv('GEMINI_API_KEY')
        
        if not gemini_key:
            print("  ⚠️  GEMINI_API_KEY 未设置")
            print("  服务将启动但 AI 功能可能不可用")
            print("\n  设置方法:")
            print("    Windows: set GEMINI_API_KEY=your_key_here")
            print("    Linux/Mac: export GEMINI_API_KEY=your_key_here")
            return False
        else:
            print(f"  ✓ GEMINI_API_KEY 已设置")
            return True
    
    def start_backend(self):
        """启动后端服务"""
        print(f"\n启动 AI 后端服务...")
        
        if not Path(self.backend_script).exists():
            print(f"✗ 找不到脚本: {self.backend_script}")
            return False
        
        try:
            # 在后台启动服务
            if sys.platform == 'win32':
                # Windows: 使用 START 命令在新窗口启动
                self.process = subprocess.Popen(
                    ['start', 'cmd', '/k', sys.executable, self.backend_script],
                    shell=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            else:
                # Linux/Mac: 使用 nohup 在后台启动
                self.process = subprocess.Popen(
                    [sys.executable, self.backend_script],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            
            print("✓ 服务启动命令已执行")
            
            # 等待服务启动
            print("\n等待服务就绪...")
            max_wait = 30
            for i in range(max_wait):
                time.sleep(1)
                if self.check_if_running():
                    print(f"✓ 服务已就绪 (耗时 {i+1} 秒)")
                    return True
                
                if (i + 1) % 5 == 0:
                    print(f"  等待中... ({i+1}/{max_wait}秒)")
            
            print("✗ 服务启动超时")
            return False
        
        except Exception as e:
            print(f"✗ 启动失败: {e}")
            return False
    
    def verify_service(self):
        """验证服务功能"""
        print("\n验证服务功能...")
        
        try:
            # 检查健康状态
            response = requests.get(f'{self.backend_url}/health', timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                
                print(f"  ✓ 健康检查通过")
                print(f"  Gemini: {'✓' if data.get('gemini') else '✗'}")
                print(f"  节点数: {data.get('nodes', 0)}")
                print(f"  最佳实践: {data.get('best_practices', 0)}")
                
                return data.get('gemini', False)
            else:
                print(f"  ✗ 健康检查失败: HTTP {response.status_code}")
                return False
        
        except Exception as e:
            print(f"  ✗ 验证失败: {e}")
            return False
    
    def run(self):
        """执行自动启动流程"""
        # 1. 检查是否已运行
        if self.check_if_running():
            if self.verify_service():
                print("\n✓ AI 后端服务已就绪，可以开始测试")
                return True
        
        # 2. 检查依赖
        if not self.check_dependencies():
            return False
        
        # 3. 检查环境变量
        self.check_env_vars()
        
        # 4. 启动服务
        if not self.start_backend():
            return False
        
        # 5. 验证服务
        if not self.verify_service():
            print("\n⚠️  服务已启动但功能可能不完整")
            print("请检查 GEMINI_API_KEY 是否正确设置")
        
        print("\n" + "=" * 60)
        print("✓ AI 后端服务已启动并就绪")
        print("=" * 60)
        print(f"\n服务地址: {self.backend_url}")
        print(f"API 文档: {self.backend_url}/docs")
        print("\n可以开始测试了！")
        
        return True


def main():
    """主函数"""
    starter = AIBackendAutoStarter()
    
    success = starter.run()
    
    if not success:
        print("\n✗ 自动启动失败")
        print("\n手动启动方法:")
        print(f"  python {starter.backend_script}")
        sys.exit(1)
    
    sys.exit(0)


if __name__ == '__main__':
    main()

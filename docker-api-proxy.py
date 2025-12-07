#!/usr/bin/env python3
"""
Docker API 代理服务 - 为 n8n 控制面板提供 Docker 信息
运行: python docker-api-proxy.py
"""

from flask import Flask, jsonify
from flask_cors import CORS
import docker
import logging

app = Flask(__name__)
CORS(app)  # 允许跨域请求

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    client = docker.from_env()
    logger.info("✅ Docker 客户端连接成功")
except Exception as e:
    logger.error(f"❌ Docker 连接失败: {e}")
    client = None

@app.route('/docker/containers', methods=['GET'])
def get_containers():
    """获取所有容器列表"""
    if not client:
        return jsonify({"error": "Docker 未连接"}), 500
    
    try:
        containers = client.containers.list(all=True)
        result = []
        for c in containers:
            result.append({
                "Id": c.short_id,
                "Names": [c.name],
                "Image": c.image.tags[0] if c.image.tags else c.image.short_id,
                "State": c.status,
                "Status": c.attrs['State']['Status'],
                "Ports": c.attrs['NetworkSettings']['Ports']
            })
        return jsonify(result)
    except Exception as e:
        logger.error(f"获取容器失败: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/docker/restart/<container_name>', methods=['POST'])
def restart_container(container_name):
    """重启指定容器"""
    if not client:
        return jsonify({"error": "Docker 未连接"}), 500
    
    try:
        container = client.containers.get(container_name)
        container.restart()
        logger.info(f"✅ 容器 {container_name} 已重启")
        return jsonify({"success": True, "message": f"容器 {container_name} 已重启"})
    except Exception as e:
        logger.error(f"重启容器失败: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/docker/stop/<container_name>', methods=['POST'])
def stop_container(container_name):
    """停止指定容器"""
    if not client:
        return jsonify({"error": "Docker 未连接"}), 500
    
    try:
        container = client.containers.get(container_name)
        container.stop()
        logger.info(f"✅ 容器 {container_name} 已停止")
        return jsonify({"success": True, "message": f"容器 {container_name} 已停止"})
    except Exception as e:
        logger.error(f"停止容器失败: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/docker/start/<container_name>', methods=['POST'])
def start_container(container_name):
    """启动指定容器"""
    if not client:
        return jsonify({"error": "Docker 未连接"}), 500
    
    try:
        container = client.containers.get(container_name)
        container.start()
        logger.info(f"✅ 容器 {container_name} 已启动")
        return jsonify({"success": True, "message": f"容器 {container_name} 已启动"})
    except Exception as e:
        logger.error(f"启动容器失败: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({
        "status": "ok",
        "docker_connected": client is not None
    })

if __name__ == '__main__':
    print("🚀 Docker API 代理服务启动中...")
    print("📍 访问地址: http://localhost:8888")
    print("🔗 API 端点:")
    print("   - GET  /docker/containers")
    print("   - POST /docker/restart/<name>")
    print("   - POST /docker/stop/<name>")
    print("   - POST /docker/start/<name>")
    app.run(host='0.0.0.0', port=8888, debug=False)

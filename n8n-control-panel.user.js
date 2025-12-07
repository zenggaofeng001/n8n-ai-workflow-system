// ==UserScript==
// @name         n8n 智能控制面板
// @namespace    http://tampermonkey.net/
// @version      1.0
// @description  在 n8n 中按 Ctrl+Shift+M 调出管理面板
// @author       You
// @match        http://localhost:5679/*
// @grant        GM_xmlhttpRequest
// @connect      localhost
// ==/UserScript==

(function() {
    'use strict';

    let panelVisible = false;
    let panel = null;

    // 创建控制面板
    function createPanel() {
        panel = document.createElement('div');
        panel.id = 'n8n-control-panel';
        panel.style.cssText = `
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 800px;
            max-height: 80vh;
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 2px solid #3b82f6;
            border-radius: 16px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.8);
            z-index: 999999;
            display: none;
            overflow: hidden;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        `;

        panel.innerHTML = `
            <div style="background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%); padding: 16px; display: flex; justify-content: space-between; align-items: center;">
                <h2 style="margin: 0; color: white; font-size: 18px; font-weight: 600;">
                    🎛️ n8n 智能控制中心
                </h2>
                <button id="close-panel" style="background: rgba(255,255,255,0.2); border: none; color: white; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-size: 14px; font-weight: 500;">
                    关闭 (Esc)
                </button>
            </div>
            <div style="padding: 20px; overflow-y: auto; max-height: calc(80vh - 70px);">
                <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin-bottom: 20px;">
                    <div class="stat-card" style="background: rgba(59, 130, 246, 0.1); border: 1px solid rgba(59, 130, 246, 0.3); border-radius: 12px; padding: 16px;">
                        <div style="color: #60a5fa; font-size: 12px; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;">Docker 容器</div>
                        <div id="docker-count" style="color: white; font-size: 32px; font-weight: 700;">-</div>
                    </div>
                    <div class="stat-card" style="background: rgba(139, 92, 246, 0.1); border: 1px solid rgba(139, 92, 246, 0.3); border-radius: 12px; padding: 16px;">
                        <div style="color: #a78bfa; font-size: 12px; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;">运行中</div>
                        <div id="running-count" style="color: white; font-size: 32px; font-weight: 700;">-</div>
                    </div>
                </div>

                <div style="background: rgba(255,255,255,0.05); border-radius: 12px; padding: 16px; margin-bottom: 20px;">
                    <h3 style="color: white; margin: 0 0 16px 0; font-size: 16px; font-weight: 600;">🚀 快速操作</h3>
                    <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px;">
                        <button onclick="window.n8nPanel.restartN8n()" class="action-btn" style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); border: none; color: white; padding: 12px; border-radius: 8px; cursor: pointer; font-weight: 500; transition: transform 0.2s;">
                            🔄 重启 n8n
                        </button>
                        <button onclick="window.n8nPanel.openGemini()" class="action-btn" style="background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%); border: none; color: white; padding: 12px; border-radius: 8px; cursor: pointer; font-weight: 500; transition: transform 0.2s;">
                            🤖 Gemini 服务
                        </button>
                        <button onclick="window.n8nPanel.refreshContainers()" class="action-btn" style="background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%); border: none; color: white; padding: 12px; border-radius: 8px; cursor: pointer; font-weight: 500; transition: transform 0.2s;">
                            🔍 刷新状态
                        </button>
                        <button onclick="window.n8nPanel.openDocs()" class="action-btn" style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); border: none; color: white; padding: 12px; border-radius: 8px; cursor: pointer; font-weight: 500; transition: transform 0.2s;">
                            📚 查看文档
                        </button>
                    </div>
                </div>

                <div style="background: rgba(255,255,255,0.05); border-radius: 12px; padding: 16px;">
                    <h3 style="color: white; margin: 0 0 16px 0; font-size: 16px; font-weight: 600;">🐳 Docker 容器状态</h3>
                    <div id="containers-list" style="color: #94a3b8; font-size: 14px;">
                        加载中...
                    </div>
                </div>
            </div>
        `;

        // 添加按钮悬停效果
        const style = document.createElement('style');
        style.textContent = `
            .action-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(0,0,0,0.3);
            }
            .action-btn:active {
                transform: translateY(0);
            }
            #n8n-control-panel::-webkit-scrollbar {
                width: 8px;
            }
            #n8n-control-panel::-webkit-scrollbar-track {
                background: rgba(255,255,255,0.05);
                border-radius: 4px;
            }
            #n8n-control-panel::-webkit-scrollbar-thumb {
                background: rgba(59, 130, 246, 0.5);
                border-radius: 4px;
            }
            #n8n-control-panel::-webkit-scrollbar-thumb:hover {
                background: rgba(59, 130, 246, 0.7);
            }
        `;
        document.head.appendChild(style);

        document.body.appendChild(panel);

        // 关闭按钮
        document.getElementById('close-panel').addEventListener('click', togglePanel);

        // 点击外部关闭
        panel.addEventListener('click', (e) => {
            if (e.target === panel) togglePanel();
        });
    }

    // 切换面板显示
    function togglePanel() {
        if (!panel) createPanel();
        
        panelVisible = !panelVisible;
        panel.style.display = panelVisible ? 'block' : 'none';
        
        if (panelVisible) {
            loadContainers();
        }
    }

    // 加载容器信息
    async function loadContainers() {
        try {
            const response = await fetch('http://localhost:8888/docker/containers');
            const data = await response.json();
            
            const running = data.filter(c => c.State === 'running').length;
            document.getElementById('docker-count').textContent = data.length;
            document.getElementById('running-count').textContent = running;
            
            const containersList = document.getElementById('containers-list');
            containersList.innerHTML = data.slice(0, 10).map(c => `
                <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px; background: rgba(255,255,255,0.03); border-radius: 8px; margin-bottom: 8px;">
                    <div>
                        <div style="color: white; font-weight: 500; margin-bottom: 4px;">${c.Names[0].replace('/', '')}</div>
                        <div style="font-size: 12px; color: #64748b;">${c.Image}</div>
                    </div>
                    <div style="padding: 4px 12px; border-radius: 6px; font-size: 12px; font-weight: 600; ${
                        c.State === 'running' 
                            ? 'background: rgba(16, 185, 129, 0.2); color: #10b981;' 
                            : 'background: rgba(239, 68, 68, 0.2); color: #ef4444;'
                    }">
                        ${c.State === 'running' ? '● 运行中' : '○ 已停止'}
                    </div>
                </div>
            `).join('');
        } catch (error) {
            document.getElementById('containers-list').innerHTML = `
                <div style="color: #ef4444; padding: 12px; background: rgba(239, 68, 68, 0.1); border-radius: 8px;">
                    ⚠️ 无法连接到 Docker API (${error.message})
                </div>
            `;
        }
    }

    // 全局操作函数
    window.n8nPanel = {
        restartN8n: async () => {
            if (confirm('确定要重启 n8n 容器吗？')) {
                try {
                    await fetch('http://localhost:8888/docker/restart/n8n-setup-n8n-1', { method: 'POST' });
                    alert('✅ n8n 重启命令已发送');
                    setTimeout(() => loadContainers(), 2000);
                } catch (e) {
                    alert('❌ 重启失败: ' + e.message);
                }
            }
        },
        openGemini: () => {
            window.open('http://localhost:8010/health', '_blank');
        },
        refreshContainers: () => {
            loadContainers();
        },
        openDocs: () => {
            window.open('http://localhost:3000', '_blank');
        }
    };

    // 键盘快捷键
    document.addEventListener('keydown', (e) => {
        // Ctrl+Shift+M 或 Cmd+Shift+M
        if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key === 'M') {
            e.preventDefault();
            togglePanel();
        }
        // ESC 关闭
        if (e.key === 'Escape' && panelVisible) {
            togglePanel();
        }
    });

    console.log('✅ n8n 控制面板已加载！按 Ctrl+Shift+M 打开');
})();

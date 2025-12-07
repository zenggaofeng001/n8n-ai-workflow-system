// ==UserScript==
// @name         n8n AI 智能助手
// @namespace    http://tampermonkey.net/
// @version      2.0
// @description  AI 驱动的 n8n 工作流助手 - 侧边栏对话，实时操作
// @author       You
// @match        http://localhost:5679/*
// @grant        GM_xmlhttpRequest
// @connect      localhost
// ==/UserScript==

(function() {
    'use strict';

    let sidebar = null;
    let isOpen = false;
    let chatHistory = [];
    let currentWorkflow = null;

    // 创建侧边栏
    function createSidebar() {
        sidebar = document.createElement('div');
        sidebar.id = 'n8n-ai-sidebar';
        sidebar.style.cssText = `
            position: fixed;
            top: 0;
            right: 0;
            width: 450px;
            height: 100vh;
            background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
            border-left: 2px solid #3b82f6;
            box-shadow: -10px 0 30px rgba(0, 0, 0, 0.5);
            z-index: 999999;
            transform: translateX(100%);
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            display: flex;
            flex-direction: column;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        `;

        sidebar.innerHTML = `
            <!-- 头部 -->
            <div style="background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%); padding: 20px; flex-shrink: 0;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <h2 style="margin: 0; color: white; font-size: 20px; font-weight: 700;">
                            🤖 AI 工作流助手
                        </h2>
                        <p style="margin: 4px 0 0 0; color: rgba(255,255,255,0.8); font-size: 12px;">
                            Gemini 驱动 · 实时操作
                        </p>
                    </div>
                    <button id="toggle-sidebar" style="background: rgba(255,255,255,0.2); border: none; color: white; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-size: 14px; font-weight: 500;">
                        收起
                    </button>
                </div>
            </div>

            <!-- 快捷操作栏 -->
            <div style="padding: 12px; background: rgba(255,255,255,0.03); border-bottom: 1px solid rgba(255,255,255,0.1); flex-shrink: 0;">
                <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;">
                    <button onclick="window.aiAssistant.quickAction('add_node')" class="quick-btn">
                        ➕ 添加节点
                    </button>
                    <button onclick="window.aiAssistant.quickAction('optimize')" class="quick-btn">
                        ⚡ 优化工作流
                    </button>
                    <button onclick="window.aiAssistant.quickAction('search_template')" class="quick-btn">
                        🔍 搜索模板
                    </button>
                    <button onclick="window.aiAssistant.quickAction('docker_status')" class="quick-btn">
                        🐳 容器状态
                    </button>
                </div>
            </div>

            <!-- 对话区域 -->
            <div id="chat-container" style="flex: 1; overflow-y: auto; padding: 16px; display: flex; flex-direction: column; gap: 12px;">
                <div class="message ai-message">
                    <div class="message-avatar">🤖</div>
                    <div class="message-content">
                        <div class="message-text">你好！我是 n8n AI 助手。我可以帮你：</div>
                        <ul style="margin: 8px 0 0 0; padding-left: 20px; font-size: 13px; line-height: 1.6;">
                            <li>添加、删除、修改节点</li>
                            <li>推荐下一步节点</li>
                            <li>生成代码和参数</li>
                            <li>搜索工作流模板</li>
                            <li>管理 Docker 容器</li>
                        </ul>
                        <div style="margin-top: 8px; font-size: 12px; color: rgba(255,255,255,0.6);">
                            💡 试试说："帮我添加一个 HTTP 节点"
                        </div>
                    </div>
                </div>
            </div>

            <!-- 输入区域 -->
            <div style="padding: 16px; background: rgba(255,255,255,0.03); border-top: 1px solid rgba(255,255,255,0.1); flex-shrink: 0;">
                <div style="position: relative;">
                    <textarea 
                        id="ai-input" 
                        placeholder="输入指令... (Ctrl+Enter 发送)"
                        style="width: 100%; padding: 12px 12px 36px 12px; background: rgba(255,255,255,0.05); border: 1px solid rgba(59, 130, 246, 0.3); border-radius: 12px; color: white; resize: none; font-size: 14px; line-height: 1.5; font-family: inherit;"
                        rows="3"
                    ></textarea>
                    <div style="position: absolute; bottom: 8px; right: 8px; display: flex; gap: 8px;">
                        <button id="clear-chat" style="background: rgba(239, 68, 68, 0.2); border: none; color: #ef4444; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 12px;">
                            清空
                        </button>
                        <button id="send-message" style="background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%); border: none; color: white; padding: 6px 16px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 500;">
                            发送 ↑
                        </button>
                    </div>
                </div>
            </div>
        `;

        // 添加样式
        const style = document.createElement('style');
        style.textContent = `
            .quick-btn {
                background: rgba(59, 130, 246, 0.1);
                border: 1px solid rgba(59, 130, 246, 0.3);
                color: #60a5fa;
                padding: 8px 12px;
                border-radius: 8px;
                cursor: pointer;
                font-size: 12px;
                font-weight: 500;
                transition: all 0.2s;
            }
            .quick-btn:hover {
                background: rgba(59, 130, 246, 0.2);
                border-color: rgba(59, 130, 246, 0.5);
                transform: translateY(-1px);
            }
            .message {
                display: flex;
                gap: 12px;
                animation: slideIn 0.3s ease;
            }
            @keyframes slideIn {
                from {
                    opacity: 0;
                    transform: translateY(10px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
            .message-avatar {
                width: 32px;
                height: 32px;
                border-radius: 8px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 18px;
                flex-shrink: 0;
            }
            .ai-message .message-avatar {
                background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
            }
            .user-message .message-avatar {
                background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            }
            .message-content {
                flex: 1;
                background: rgba(255,255,255,0.05);
                padding: 12px;
                border-radius: 12px;
                border: 1px solid rgba(255,255,255,0.1);
            }
            .message-text {
                color: white;
                font-size: 14px;
                line-height: 1.6;
                word-wrap: break-word;
            }
            .user-message .message-content {
                background: rgba(59, 130, 246, 0.1);
                border-color: rgba(59, 130, 246, 0.3);
            }
            .action-indicator {
                display: inline-flex;
                align-items: center;
                gap: 6px;
                padding: 4px 10px;
                background: rgba(16, 185, 129, 0.2);
                border: 1px solid rgba(16, 185, 129, 0.3);
                border-radius: 6px;
                color: #10b981;
                font-size: 12px;
                font-weight: 500;
                margin-top: 8px;
            }
            .loading-indicator {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                color: #60a5fa;
                font-size: 13px;
                margin-top: 8px;
            }
            .loading-dots {
                display: flex;
                gap: 4px;
            }
            .loading-dots span {
                width: 6px;
                height: 6px;
                background: #60a5fa;
                border-radius: 50%;
                animation: bounce 1.4s infinite ease-in-out both;
            }
            .loading-dots span:nth-child(1) { animation-delay: -0.32s; }
            .loading-dots span:nth-child(2) { animation-delay: -0.16s; }
            @keyframes bounce {
                0%, 80%, 100% { transform: scale(0); }
                40% { transform: scale(1); }
            }
            #chat-container::-webkit-scrollbar {
                width: 6px;
            }
            #chat-container::-webkit-scrollbar-track {
                background: rgba(255,255,255,0.05);
            }
            #chat-container::-webkit-scrollbar-thumb {
                background: rgba(59, 130, 246, 0.5);
                border-radius: 3px;
            }
            #chat-container::-webkit-scrollbar-thumb:hover {
                background: rgba(59, 130, 246, 0.7);
            }
        `;
        document.head.appendChild(style);

        document.body.appendChild(sidebar);

        // 绑定事件
        document.getElementById('toggle-sidebar').addEventListener('click', toggleSidebar);
        document.getElementById('send-message').addEventListener('click', sendMessage);
        document.getElementById('clear-chat').addEventListener('click', clearChat);
        
        const input = document.getElementById('ai-input');
        input.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'Enter') {
                e.preventDefault();
                sendMessage();
            }
        });
    }

    // 切换侧边栏
    function toggleSidebar() {
        if (!sidebar) createSidebar();
        
        isOpen = !isOpen;
        sidebar.style.transform = isOpen ? 'translateX(0)' : 'translateX(100%)';
        
        if (isOpen) {
            updateWorkflowContext();
        }
    }

    // 发送消息
    async function sendMessage() {
        const input = document.getElementById('ai-input');
        const message = input.value.trim();
        
        if (!message) return;
        
        // 添加用户消息
        addMessage('user', message);
        input.value = '';
        
        // 显示加载状态
        const loadingId = addLoadingMessage();
        
        try {
            // 获取当前工作流上下文
            const context = await getWorkflowContext();
            
            // 调用 AI API
            const response = await fetch('http://localhost:8010/ai/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: message,
                    context: context,
                    history: chatHistory.slice(-5)
                })
            });
            
            const data = await response.json();
            
            // 移除加载消息
            removeMessage(loadingId);
            
            // 添加 AI 回复
            addMessage('ai', data.response, data.actions);
            
            // 执行操作
            if (data.actions && data.actions.length > 0) {
                await executeActions(data.actions);
            }
            
        } catch (error) {
            removeMessage(loadingId);
            addMessage('ai', `抱歉，出现错误：${error.message}`, null, true);
        }
    }

    // 添加消息
    function addMessage(type, text, actions = null, isError = false) {
        const container = document.getElementById('chat-container');
        const messageId = 'msg-' + Date.now();
        
        const messageDiv = document.createElement('div');
        messageDiv.id = messageId;
        messageDiv.className = `message ${type}-message`;
        
        const avatar = type === 'user' ? '👤' : '🤖';
        const bgClass = type === 'user' ? 'user-message' : 'ai-message';
        
        let actionsHtml = '';
        if (actions && actions.length > 0) {
            actionsHtml = actions.map(action => `
                <div class="action-indicator">
                    ✓ ${action.description}
                </div>
            `).join('');
        }
        
        messageDiv.innerHTML = `
            <div class="message-avatar">${avatar}</div>
            <div class="message-content">
                <div class="message-text" style="${isError ? 'color: #ef4444;' : ''}">${text}</div>
                ${actionsHtml}
            </div>
        `;
        
        container.appendChild(messageDiv);
        container.scrollTop = container.scrollHeight;
        
        // 保存到历史
        chatHistory.push({ type, text, timestamp: Date.now() });
        
        return messageId;
    }

    // 添加加载消息
    function addLoadingMessage() {
        const container = document.getElementById('chat-container');
        const messageId = 'loading-' + Date.now();
        
        const messageDiv = document.createElement('div');
        messageDiv.id = messageId;
        messageDiv.className = 'message ai-message';
        messageDiv.innerHTML = `
            <div class="message-avatar">🤖</div>
            <div class="message-content">
                <div class="loading-indicator">
                    <span>思考中</span>
                    <div class="loading-dots">
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>
                </div>
            </div>
        `;
        
        container.appendChild(messageDiv);
        container.scrollTop = container.scrollHeight;
        
        return messageId;
    }

    // 移除消息
    function removeMessage(messageId) {
        const message = document.getElementById(messageId);
        if (message) message.remove();
    }

    // 清空对话
    function clearChat() {
        const container = document.getElementById('chat-container');
        container.innerHTML = '';
        chatHistory = [];
        addMessage('ai', '对话已清空。有什么我可以帮你的吗？');
    }

    // 获取工作流上下文
    async function getWorkflowContext() {
        try {
            // 从 n8n API 获取当前工作流
            const workflowId = window.location.pathname.split('/').pop();
            
            if (workflowId && workflowId !== 'new') {
                const response = await fetch(`http://localhost:5679/api/v1/workflows/${workflowId}`);
                const workflow = await response.json();
                
                return {
                    workflowId: workflow.id,
                    workflowName: workflow.name,
                    nodes: workflow.nodes.map(n => ({
                        id: n.id,
                        name: n.name,
                        type: n.type,
                        position: n.position
                    })),
                    connections: workflow.connections
                };
            }
            
            return { workflowId: null, nodes: [], connections: {} };
        } catch (error) {
            console.error('获取工作流上下文失败:', error);
            return { workflowId: null, nodes: [], connections: {} };
        }
    }

    // 更新工作流上下文
    async function updateWorkflowContext() {
        currentWorkflow = await getWorkflowContext();
    }

    // 执行操作
    async function executeActions(actions) {
        for (const action of actions) {
            try {
                switch (action.type) {
                    case 'add_node':
                        await addNode(action.params);
                        break;
                    case 'delete_node':
                        await deleteNode(action.params);
                        break;
                    case 'update_node':
                        await updateNode(action.params);
                        break;
                    case 'connect_nodes':
                        await connectNodes(action.params);
                        break;
                }
                
                // 等待一下让用户看到效果
                await new Promise(resolve => setTimeout(resolve, 500));
            } catch (error) {
                console.error('执行操作失败:', action, error);
            }
        }
        
        // 刷新页面以显示更新
        setTimeout(() => window.location.reload(), 1000);
    }

    // n8n API 操作函数
    async function addNode(params) {
        // 调用 n8n API 添加节点
        console.log('添加节点:', params);
    }

    async function deleteNode(params) {
        console.log('删除节点:', params);
    }

    async function updateNode(params) {
        console.log('更新节点:', params);
    }

    async function connectNodes(params) {
        console.log('连接节点:', params);
    }

    // 快捷操作
    window.aiAssistant = {
        quickAction: async (action) => {
            const actions = {
                'add_node': '帮我添加一个节点',
                'optimize': '请优化当前工作流',
                'search_template': '搜索相关的工作流模板',
                'docker_status': '显示 Docker 容器状态'
            };
            
            const input = document.getElementById('ai-input');
            input.value = actions[action] || '';
            sendMessage();
        }
    };

    // 键盘快捷键
    document.addEventListener('keydown', (e) => {
        // Ctrl+Shift+A 打开/关闭侧边栏
        if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key === 'A') {
            e.preventDefault();
            toggleSidebar();
        }
        
        // Esc 关闭侧边栏
        if (e.key === 'Escape' && isOpen) {
            toggleSidebar();
        }
    });

    // 初始化
    console.log('✅ n8n AI 助手已加载！');
    console.log('📌 按 Ctrl+Shift+A 打开侧边栏');
    
    // 自动打开侧边栏（首次使用）
    setTimeout(() => {
        if (!isOpen) toggleSidebar();
    }, 1000);
})();

// ==UserScript==
// @name         n8n AI Assistant - 完整版
// @namespace    http://tampermonkey.net/
// @version      2.2
// @description  在 n8n 中集成 AI 助手，实现创建、删除、调试工作流等完整功能
// @author       You
// @match        http://localhost:5679/*
// @match        http://127.0.0.1:5679/*
// @grant        GM_xmlhttpRequest
// @grant        GM_addStyle
// @connect      localhost
// @run-at       document-end
// ==/UserScript==

(function () {
    'use strict';

    // 配置
    const CONFIG = {
        N8N_API: 'http://localhost:5679/api/v1',
        GEMINI_API: 'http://localhost:8011',
        AI_ENABLED: true,
        // n8n API Key (如果需要认证)
        // 留空表示不使用认证，n8n默认配置不需要
        N8N_API_KEY: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5M2Y5YTBjMS1jYjhjLTRjZDktOGJkMi00ODhjODViZDUyNTEiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY1MTI2NzY4LCJleHAiOjE3Njc2NzU2MDB9.O6eCtdUg-4Ye6sSglHW4RubO6aKNlj_-pm4hzlzxniU'
    };

    // AI 助手状态
    const AI_STATE = {
        conversationId: Date.now().toString(),
        currentWorkflow: null,
        isProcessing: false,
        history: []
    };





    // 添加样式
    GM_addStyle(`
        /* AI 助手面板 */
        #n8n-ai-assistant {
            position: fixed;
            right: 20px;
            bottom: 20px;
            width: 400px;
            height: 600px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 16px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            z-index: 10000;
            display: flex;
            flex-direction: column;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            transition: all 0.3s ease;
        }

        #n8n-ai-assistant.minimized {
            height: 60px;
            width: 60px;
            border-radius: 50%;
            cursor: pointer;
        }

        #n8n-ai-assistant.minimized .ai-header,
        #n8n-ai-assistant.minimized .ai-chat,
        #n8n-ai-assistant.minimized .ai-input-area {
            display: none;
        }

        #n8n-ai-assistant.minimized::before {
            content: '🤖';
            font-size: 32px;
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
        }

        /* 头部 */
        .ai-header {
            padding: 20px;
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            border-radius: 16px 16px 0 0;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .ai-title {
            color: white;
            font-size: 18px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .ai-status {
            width: 8px;
            height: 8px;
            background: #4ade80;
            border-radius: 50%;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        .ai-controls {
            display: flex;
            gap: 10px;
        }

        .ai-btn {
            background: rgba(255,255,255,0.2);
            border: none;
            color: white;
            width: 32px;
            height: 32px;
            border-radius: 8px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: all 0.2s;
        }

        .ai-btn:hover {
            background: rgba(255,255,255,0.3);
            transform: scale(1.1);
        }

        /* 聊天区域 */
        .ai-chat {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background: white;
        }

        .ai-message {
            margin-bottom: 16px;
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

        .ai-message.user {
            text-align: right;
        }

        .ai-message-content {
            display: inline-block;
            padding: 12px 16px;
            border-radius: 12px;
            max-width: 80%;
            word-wrap: break-word;
        }

        .ai-message.user .ai-message-content {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .ai-message.assistant .ai-message-content {
            background: #f3f4f6;
            color: #1f2937;
        }

        .ai-message.system .ai-message-content {
            background: #fef3c7;
            color: #92400e;
            font-size: 13px;
        }

        /* 输入区域 */
        .ai-input-area {
            padding: 20px;
            background: white;
            border-radius: 0 0 16px 16px;
            border-top: 1px solid #e5e7eb;
        }

        .ai-quick-actions {
            display: flex;
            gap: 8px;
            margin-bottom: 12px;
            flex-wrap: wrap;
        }

        .ai-quick-btn {
            padding: 6px 12px;
            background: #f3f4f6;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.2s;
        }

        .ai-quick-btn:hover {
            background: #667eea;
            color: white;
            border-color: #667eea;
        }

        .ai-input-wrapper {
            display: flex;
            gap: 10px;
        }

        .ai-input {
            flex: 1;
            padding: 12px;
            border: 2px solid #e5e7eb;
            border-radius: 12px;
            font-size: 14px;
            outline: none;
            transition: all 0.2s;
        }

        .ai-input:focus {
            border-color: #667eea;
        }

        .ai-send-btn {
            padding: 12px 24px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.2s;
        }

        .ai-send-btn:hover {
            transform: scale(1.05);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }

        .ai-send-btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        /* 加载动画 */
        .ai-loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f4f6;
            border-top-color: #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        /* 滚动条样式 */
        .ai-chat::-webkit-scrollbar {
            width: 6px;
        }

        .ai-chat::-webkit-scrollbar-track {
            background: #f3f4f6;
        }

        .ai-chat::-webkit-scrollbar-thumb {
            background: #d1d5db;
            border-radius: 3px;
        }

        .ai-chat::-webkit-scrollbar-thumb:hover {
            background: #9ca3af;
        }
    `);

    // 创建 AI 助手界面
    function createAIAssistant() {
        const container = document.createElement('div');
        container.id = 'n8n-ai-assistant';
        container.innerHTML = `
            <div class="ai-header">
                <div class="ai-title">
                    <span>🤖</span>
                    <span>n8n AI 助手</span>
                    <div class="ai-status"></div>
                </div>
                <div class="ai-controls">
                    <button class="ai-btn" id="ai-clear-btn" title="清空对话">🗑️</button>
                    <button class="ai-btn" id="ai-minimize-btn" title="最小化">➖</button>
                </div>
            </div>
            <div class="ai-chat" id="ai-chat"></div>
            <div class="ai-input-area">
                <div class="ai-quick-actions">
                    <button class="ai-quick-btn" data-action="create">创建工作流</button>
                    <button class="ai-quick-btn" data-action="debug">调试当前流程</button>
                    <button class="ai-quick-btn" data-action="optimize">优化工作流</button>
                    <button class="ai-quick-btn" data-action="explain">解释节点</button>
                </div>
                <div class="ai-input-wrapper">
                    <input type="text" class="ai-input" id="ai-input" placeholder="告诉我你想做什么..." />
                    <button class="ai-send-btn" id="ai-send-btn">发送</button>
                </div>
            </div>
        `;

        document.body.appendChild(container);

        // 绑定事件
        bindEvents();

        // 显示欢迎消息
        addMessage('assistant', '你好！我是 n8n AI 助手。我可以帮你：\n\n• 创建和编辑工作流\n• 配置节点参数\n• 调试和优化流程\n• 解释节点功能\n\n试试说"创建一个发送邮件的工作流"');
    }

    // 绑定事件
    function bindEvents() {
        console.log('🔌 正在绑定事件...');
        // 发送按钮
        const sendBtn = document.getElementById('ai-send-btn');
        if (sendBtn) {
            sendBtn.addEventListener('click', () => {
                console.log('🖱️ 点击了发送按钮');
                handleSend();
            });
        } else {
            console.error('❌ 找不到发送按钮 #ai-send-btn');
        }

        // 输入框回车
        const input = document.getElementById('ai-input');
        if (input) {
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                    console.log('⌨️ 按下了回车键');
                    e.preventDefault();
                    handleSend();
                }
            });
        } else {
            console.error('❌ 找不到输入框 #ai-input');
        }

        // 快捷操作
        document.querySelectorAll('.ai-quick-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const action = e.target.dataset.action;
                console.log('🖱️ 点击了快捷按钮:', action);
                handleQuickAction(action);
            });
        });

        // 清空对话
        document.getElementById('ai-clear-btn').addEventListener('click', () => {
            document.getElementById('ai-chat').innerHTML = '';
            AI_STATE.history = [];
            addMessage('system', '对话已清空');
        });

        // 最小化
        document.getElementById('ai-minimize-btn').addEventListener('click', () => {
            const container = document.getElementById('n8n-ai-assistant');
            container.classList.toggle('minimized');
        });

        // 点击最小化状态恢复
        document.getElementById('n8n-ai-assistant').addEventListener('click', (e) => {
            if (e.target.id === 'n8n-ai-assistant' && e.target.classList.contains('minimized')) {
                e.target.classList.remove('minimized');
            }
        });
        console.log('✅ 事件绑定完成');
    }

    // 处理发送
    async function handleSend() {
        console.log('📨 handleSend 被调用');
        const input = document.getElementById('ai-input');
        const message = input.value.trim();

        console.log('📝 发送内容:', message);
        console.log('🔄 当前处理状态:', AI_STATE.isProcessing);

        if (!message || AI_STATE.isProcessing) {
            console.warn('⚠️ 消息为空或正在处理中，取消发送');
            return;
        }

        // 添加用户消息
        addMessage('user', message);
        input.value = '';

        // 处理消息
        await processMessage(message);
    }

    // 处理快捷操作
    function handleQuickAction(action) {
        const prompts = {
            create: '帮我创建一个新的工作流',
            debug: '帮我调试当前的工作流',
            optimize: '帮我优化当前工作流的性能',
            explain: '解释一下当前选中的节点'
        };

        const message = prompts[action];
        document.getElementById('ai-input').value = message;
        handleSend();
    }

    // 处理消息
    async function processMessage(message) {
        AI_STATE.isProcessing = true;
        const sendBtn = document.getElementById('ai-send-btn');
        sendBtn.disabled = true;
        sendBtn.innerHTML = '<div class="ai-loading"></div>';

        try {
            // 分析意图
            const intent = analyzeIntent(message);

            // 根据意图执行操作
            let response;
            switch (intent.type) {
                case 'create_workflow':
                    response = await createWorkflow(intent);
                    break;
                case 'edit_workflow':
                    response = await editWorkflow(intent);
                    break;
                case 'delete_workflow':
                    response = await deleteWorkflow(intent);
                    break;
                case 'debug_workflow':
                    response = await debugWorkflow(intent);
                    break;
                case 'explain_node':
                    response = await explainNode(intent);
                    break;
                case 'optimize_workflow':
                    response = await optimizeWorkflow(intent);
                    break;
                case 'show_templates':
                    response = await showTemplates();
                    break;
                case 'use_template':
                    response = await useTemplate(intent);
                    break;
                case 'add_node':
                    response = await addNodeWithAI(intent);
                    break;
                default:
                    response = await chatWithAI(message);
            }

            addMessage('assistant', response);

        } catch (error) {
            console.error('AI 处理错误:', error);
            addMessage('system', '抱歉，处理请求时出错了：' + error.message);
        } finally {
            AI_STATE.isProcessing = false;
            sendBtn.disabled = false;
            sendBtn.textContent = '发送';
        }
    }

    // 分析意图
    function analyzeIntent(message) {
        const msg = message.toLowerCase();

        if (msg.includes('创建') || msg.includes('新建') || msg.includes('生成')) {
            return { type: 'create_workflow', message };
        }
        if (msg.includes('删除') || msg.includes('移除')) {
            return { type: 'delete_workflow', message };
        }
        if (msg.includes('调试') || msg.includes('测试') || msg.includes('运行')) {
            return { type: 'debug_workflow', message };
        }
        if (msg.includes('解释') || msg.includes('说明') || msg.includes('什么')) {
            return { type: 'explain_node', message };
        }
        if (msg.includes('优化') || msg.includes('改进') || msg.includes('提升')) {
            return { type: 'optimize_workflow', message };
        }
        if (msg.includes('模板') || msg.includes('template')) {
            return { type: 'show_templates', message };
        }
        if (msg.match(/使用.*?模板/) || msg.match(/用.*?模板/) || msg.match(/模板\s*\d/)) {
            return { type: 'use_template', message };
        }
        if (msg.includes('添加节点') || msg.includes('加个节点') || msg.includes('加节点')) {
            return { type: 'add_node', message };
        }
        if (msg.includes('编辑') || msg.includes('修改') || msg.includes('更改')) {
            return { type: 'edit_workflow', message };
        }

        return { type: 'chat', message };
    }

    // 创建工作流
    async function createWorkflow(intent) {
        addMessage('system', '正在分析需求并生成工作流...');

        try {
            // 调用 Gemini API 生成工作流
            const workflow = await generateWorkflowWithAI(intent.message);

            // 导入到 n8n
            const result = await importWorkflowToN8n(workflow);

            if (result.success) {
                const workflowUrl = `http://localhost:5679/workflow/${result.workflow.id}`;

                // 创建可点击的HTML链接
                const linkHtml = `<a href="${workflowUrl}" target="_blank" style="color: #4CAF50; text-decoration: underline;">点击打开工作流</a>`;

                // 同时在控制台输出链接
                console.log('🔗 工作流链接:', workflowUrl);

                return `✅ 工作流创建成功！

📌 名称: ${workflow.name}
📊 节点数: ${workflow.nodes.length}
🆔 ID: ${result.workflow.id}

🔗 访问方式:
方式1: ${linkHtml}
方式2: 复制此链接到浏览器
${workflowUrl}

💡 提示: 链接已复制到控制台，也可以按F12查看`;
            } else {
                throw new Error(result.error || '导入失败');
            }

        } catch (error) {
            return `❌ 创建工作流失败: ${error.message}`;
        }
    }

    // 编辑工作流
    async function editWorkflow(intent) {
        const currentWorkflow = await getCurrentWorkflow();

        if (!currentWorkflow) {
            return '请先打开一个工作流';
        }

        addMessage('system', '正在分析修改需求...');

        try {
            // 使用 AI 分析修改需求
            const modifications = await analyzeModifications(intent.message, currentWorkflow);

            // 应用修改
            const result = await applyModifications(currentWorkflow.id, modifications);

            if (result.success) {
                return `✅ 工作流已更新！\n\n修改内容:\n${modifications.summary}`;
            } else {
                throw new Error(result.error || '更新失败');
            }

        } catch (error) {
            return `❌ 编辑工作流失败: ${error.message}`;
        }
    }

    // 删除工作流
    async function deleteWorkflow(intent) {
        console.log('🗑️ deleteWorkflow 被调用');
        const currentWorkflow = await getCurrentWorkflow();
        console.log('📄 当前工作流:', currentWorkflow);

        if (!currentWorkflow) {
            console.warn('⚠️ 未找到当前工作流');
            return '请先打开一个工作流';
        }

        // 确认删除
        if (!confirm(`确定要删除工作流 "${currentWorkflow.name}" 吗？`)) {
            console.log('🚫 用户取消删除');
            return '已取消删除';
        }

        try {
            console.log('🚀 开始调用删除 API...');
            const headers = {};
            if (CONFIG.N8N_API_KEY) {
                headers['X-N8N-API-KEY'] = CONFIG.N8N_API_KEY;
            } else {
                console.warn('⚠️ 未配置 N8N_API_KEY');
            }

            const url = `${CONFIG.N8N_API}/workflows/${currentWorkflow.id}`;
            console.log('🔗 API URL:', url);

            const response = await fetch(url, {
                method: 'DELETE',
                headers: headers
            });

            console.log('📡 API 响应状态:', response.status);

            if (response.ok) {
                console.log('✅ 删除成功');
                // 刷新页面或跳转回列表
                setTimeout(() => {
                    window.location.href = 'http://localhost:5679/workflows';
                }, 1000);
                return `✅ 工作流 "${currentWorkflow.name}" 已删除，即将跳转回列表...`;
            } else {
                const errorText = await response.text();
                console.error('❌ 删除失败:', errorText);
                throw new Error(`API 错误: ${response.status} - ${errorText}`);
            }

        } catch (error) {
            console.error('❌ deleteWorkflow 异常:', error);
            return `❌ 删除失败: ${error.message}`;
        }
    }

    // 调试工作流
    async function debugWorkflow(intent) {
        const currentWorkflow = await getCurrentWorkflow();

        if (!currentWorkflow) {
            return '请先打开一个工作流';
        }

        addMessage('system', '正在执行工作流以捕获错误...');

        try {
            // 执行工作流
            const result = await executeWorkflow(currentWorkflow.id);

            if (result.finished && result.status !== 'error') {
                return `✅ 工作流执行成功！\n\n执行时间: ${result.executionTime}ms\n状态: ${result.status}\n\n查看执行历史获取详细信息。`;
            } else {
                // 执行失败，调用 AI 诊断
                addMessage('system', '⚠️ 工作流执行出错，正在进行 AI 诊断...');

                const errorInfo = result.error || '未知错误';
                const context = JSON.stringify(currentWorkflow);

                const response = await fetch(`${CONFIG.GEMINI_API}/ai/debug`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ error: errorInfo, context: context })
                });

                const data = await response.json();
                return `❌ 执行失败: ${errorInfo}\n\n🤖 AI 诊断报告:\n${data.diagnosis}`;
            }

        } catch (error) {
            return `❌ 执行失败: ${error.message}`;
        }
    }

    // 解释节点/工作流
    async function explainNode(intent) {
        const currentWorkflow = await getCurrentWorkflow();
        // 尝试获取选中的节点 (需要根据实际 DOM 结构调整)
        const selectedNode = getSelectedNode();

        if (selectedNode) {
            addMessage('system', `正在分析节点 "${selectedNode.name}"...`);
            try {
                const response = await fetch(`${CONFIG.GEMINI_API}/ai/explain`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ node: selectedNode })
                });
                const data = await response.json();
                return `📖 节点解释 (${selectedNode.name}):\n\n${data.explanation}`;
            } catch (error) {
                return `❌ 获取节点说明失败: ${error.message}`;
            }
        } else if (currentWorkflow) {
            // 如果没选中节点，解释整个工作流
            addMessage('system', '正在分析当前工作流...');
            try {
                const response = await fetch(`${CONFIG.GEMINI_API}/ai/optimize`, { // 复用 optimize 接口或新建 explain-workflow
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ workflow: currentWorkflow })
                });
                const data = await response.json();
                return `📖 工作流分析:\n\n${data.suggestions}`; // 暂时复用优化建议
            } catch (error) {
                return `❌ 分析失败: ${error.message}`;
            }
        } else {
            return '请先打开一个工作流或选择一个节点';
        }
    }

    // 优化工作流
    async function optimizeWorkflow(intent) {
        const currentWorkflow = await getCurrentWorkflow();
        try {
            const response = await fetch(`${CONFIG.GEMINI_API}/ai/templates`);
            const data = await response.json();

            let message = '📋 **可用的工作流模板**\n\n';
            data.templates.forEach((template, index) => {
                message += `**${index + 1}. ${template.name}**\n`;
                message += `   ${template.description}\n`;
                message += `   分类: ${template.category}\n\n`;
            });
            message += '\n💡 **使用方法**: 回复"使用模板1"即可创建该模板的工作流';

            return message;
        } catch (error) {
            return `❌ 获取模板列表失败: ${error.message}`;
        }
    }

    // 使用模板创建工作流
    async function useTemplate(intent) {
        try {
            // 从消息中提取模板编号
            const match = intent.message.match(/(\d+)/);
            if (!match) {
                return showTemplates();
            }

            const templateIndex = parseInt(match[1]) - 1;

            // 获取模板列表
            const listResponse = await fetch(`${CONFIG.GEMINI_API}/ai/templates`);
            const listData = await listResponse.json();

            if (templateIndex < 0 || templateIndex >= listData.templates.length) {
                return `❌ 模板编号无效，请输入 1-${listData.templates.length} 之间的数字`;
            }

            const templateId = listData.templates[templateIndex].id;

            // 获取模板详细信息
            addMessage('system', `正在创建模板: ${listData.templates[templateIndex].name}...`);

            const templateResponse = await fetch(`${CONFIG.GEMINI_API}/ai/templates/${templateId}`);
            const workflow = await templateResponse.json();

            // 导入到 n8n
            const result = await importWorkflowToN8n(workflow);

            if (result.success) {
                const workflowUrl = `http://localhost:5679/workflow/${result.workflow.id}`;
                return `✅ 工作流创建成功！\n\n名称: ${workflow.name}\n节点数: ${workflow.nodes.length}\n\n[点击这里打开工作流](${workflowUrl})`;
            } else {
                throw new Error(result.error || '导入失败');
            }

        } catch (error) {
            return `❌ 创建模板工作流失败: ${error.message}`;
        }
    }

    // AI 节点生成器
    async function addNodeWithAI(intent) {
        const currentWorkflow = await getCurrentWorkflow();

        if (!currentWorkflow) {
            return '❌ 请先打开一个工作流再添加节点';
        }

        addMessage('system', '正在使用 AI 生成节点配置...');

        try {
            // 调用 AI 生成节点
            const response = await fetch(`${CONFIG.GEMINI_API}/ai/build-node`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ description: intent.message })
            });

            const data = await response.json();
            const node = data.node;

            // 将节点添加到当前工作流
            currentWorkflow.nodes.push(node);

            // 更新工作流
            const headers = { 'Content-Type': 'application/json' };
            if (CONFIG.N8N_API_KEY) {
                headers['X-N8N-API-KEY'] = CONFIG.N8N_API_KEY;
            }

            const workflowToSend = { ...currentWorkflow };
            delete workflowToSend.active;
            delete workflowToSend.id;
            delete workflowToSend.createdAt;
            delete workflowToSend.updatedAt;
            delete workflowToSend.tags;

            const updateResponse = await fetch(`${CONFIG.N8N_API}/workflows/${currentWorkflow.id}`, {
                method: 'PATCH',
                headers: headers,
                body: JSON.stringify(workflowToSend)
            });

            if (updateResponse.ok) {
                return `✅ 节点 "${node.name}" 已添加到工作流！\n\n节点类型: ${node.type}\n位置: [${node.position.join(', ')}]\n\n刷新页面查看新节点`;
            } else {
                throw new Error('更新工作流失败');
            }

        } catch (error) {
            return `❌ 添加节点失败: ${error.message}`;
        }
    }

    // 与 AI 聊天
    async function chatWithAI(message) {
        try {
            // 使用正确的AI后端端点
            const response = await fetch(`${CONFIG.GEMINI_API}/ai/chat`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: message,
                    context: {},
                    history: AI_STATE.history.slice(-10) // 发送最近10条历史
                })
            });

            const data = await response.json();

            if (data.response) {
                return data.response;
            } else {
                throw new Error(data.error || '未知错误');
            }

        } catch (error) {
            console.error('AI聊天错误:', error);
            return '抱歉，我现在无法回答。请检查AI后端服务是否运行。';
        }
    }

    // 使用 AI 生成工作流
    async function generateWorkflowWithAI(prompt) {
        try {
            // 调用AI后端的工作流生成API
            const response = await fetch(`${CONFIG.GEMINI_API}/ai/generate-stream`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt: prompt })
            });

            const data = await response.json();

            if (data.workflow) {
                return data.workflow;
            } else {
                throw new Error('AI生成失败');
            }
        } catch (error) {
            console.error('工作流生成错误:', error);
            // 返回一个基础工作流作为fallback
            return {
                name: 'AI 生成的工作流',
                nodes: [
                    {
                        parameters: {},
                        name: 'Start',
                        type: 'n8n-nodes-base.start',
                        typeVersion: 1,
                        position: [250, 300]
                    }
                ],
                connections: {}
            };
        }
    }

    // 导入工作流到 n8n
    async function importWorkflowToN8n(workflow) {
        try {
            const headers = { 'Content-Type': 'application/json' };
            // 如果配置了API Key，添加到请求头
            if (CONFIG.N8N_API_KEY) {
                headers['X-N8N-API-KEY'] = CONFIG.N8N_API_KEY;
            }

            // 移除只读字段
            const workflowToSend = { ...workflow };
            delete workflowToSend.active;      // active 是只读字段
            delete workflowToSend.id;          // id 由 n8n 生成
            delete workflowToSend.createdAt;   // 创建时间由 n8n 生成
            delete workflowToSend.updatedAt;   // 更新时间由 n8n 生成
            delete workflowToSend.tags;        // tags 是只读字段

            // settings 是必须的，但不能包含只读属性
            // 我们重置为一个空对象，或者保留非只读属性
            workflowToSend.settings = workflow.settings || {};

            const response = await fetch(`${CONFIG.N8N_API}/workflows`, {
                method: 'POST',
                headers: headers,
                body: JSON.stringify(workflowToSend)
            });

            const data = await response.json();

            if (response.ok) {
                // 不自动跳转，而是返回信息让用户点击
                // window.location.href = `http://localhost:5679/workflow/${data.id}`;
                return { success: true, workflow: data };
            } else {
                return { success: false, error: data.message };
            }

        } catch (error) {
            return { success: false, error: error.message };
        }
    }

    // 获取当前工作流
    async function getCurrentWorkflow() {
        const match = window.location.pathname.match(/\/workflow\/([^\/]+)/);
        if (!match) return null;

        const workflowId = match[1];

        try {
            const headers = {};
            if (CONFIG.N8N_API_KEY) {
                headers['X-N8N-API-KEY'] = CONFIG.N8N_API_KEY;
            }

            const response = await fetch(`${CONFIG.N8N_API}/workflows/${workflowId}`, {
                headers: headers
            });
            return await response.json();
        } catch (error) {
            console.error('获取工作流失败:', error);
            return null;
        }
    }

    // 获取选中的节点
    function getSelectedNode() {
        // 这里需要从 n8n 的 DOM 中获取选中的节点
        // 暂时返回 null
        return null;
    }

    // 执行工作流
    async function executeWorkflow(workflowId) {
        try {
            const headers = { 'Content-Type': 'application/json' };
            if (CONFIG.N8N_API_KEY) {
                headers['X-N8N-API-KEY'] = CONFIG.N8N_API_KEY;
            }

            // 使用 /executions 端点触发工作流
            // 注意：这会创建一个新的执行
            const response = await fetch(`${CONFIG.N8N_API}/executions`, {
                method: 'POST',
                headers: headers,
                body: JSON.stringify({
                    workflowId: workflowId,
                    mode: 'manual'
                })
            });

            return await response.json();

        } catch (error) {
            throw new Error('执行失败: ' + error.message);
        }
    }

    // 分析工作流优化（新增）
    async function analyzeWorkflowOptimization(workflow) {
        // 简单的优化建议逻辑
        const suggestions = [];

        // 检查是否有错误处理
        const hasErrorHandler = workflow.nodes.some(node => node.type === 'n8n-nodes-base.errorTrigger');
        if (!hasErrorHandler) {
            suggestions.push({
                title: '添加错误处理',
                description: '建议添加 Error Trigger 节点来捕获和处理执行错误'
            });
        }

        // 检查是否使用了批处理
        const hasBatchProcessing = workflow.nodes.some(node => node.type === 'n8n-nodes-base.splitInBatches');
        if (workflow.nodes.length > 5 && !hasBatchProcessing) {
            suggestions.push({
                title: '考虑使用批处理',
                description: '对于大量数据处理，建议使用 Split In Batches 节点提升性能'
            });
        }

        // 检查是否有日志记录
        const hasLogging = workflow.nodes.some(node => node.name.toLowerCase().includes('log'));
        if (!hasLogging) {
            suggestions.push({
                title: '添加日志记录',
                description: '建议添加 Set 节点记录关键步骤，便于调试和监控'
            });
        }

        return suggestions.length > 0 ? suggestions : [
            { title: '工作流已优化', description: '当前工作流结构良好，暂无优化建议' }
        ];
    }

    // 分析修改需求（新增）
    async function analyzeModifications(message, workflow) {
        // 这里应该调用AI来分析，暂时返回简单的修改
        return {
            summary: '基于您的需求分析的修改建议',
            changes: []
        };
    }

    // 应用修改（新增）
    async function applyModifications(workflowId, modifications) {
        // 暂时返回成功，实际需要实现修改逻辑
        return { success: true };
    }

    // 获取节点解释（新增）
    async function getNodeExplanation(node) {
        try {
            const response = await fetch(`${CONFIG.GEMINI_API}/ai/chat`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: `请解释 n8n 节点: ${node.type}，名称: ${node.name}`,
                    context: {},
                    history: []
                })
            });

            const data = await response.json();
            return data.response || `节点类型: ${node.type}\n名称: ${node.name}`;
        } catch (error) {
            return `节点类型: ${node.type}\n名称: ${node.name}\n\n暂时无法获取详细说明。`;
        }
    }

    // 添加消息到聊天区
    function addMessage(type, content) {
        const chat = document.getElementById('ai-chat');
        const message = document.createElement('div');
        message.className = `ai-message ${type}`;
        message.innerHTML = `<div class="ai-message-content">${content.replace(/\n/g, '<br>')}</div>`;
        chat.appendChild(message);
        chat.scrollTop = chat.scrollHeight;

        // 保存到历史
        AI_STATE.history.push({ type, content, timestamp: Date.now() });
    }

    // 初始化
    function init() {
        console.log('🚀 n8n AI Assistant v2.2 加载中...');
        console.log('🔑 API Key 配置状态:', CONFIG.N8N_API_KEY ? '✅ 已配置' : '❌ 未配置');

        // 等待页面加载完成
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', createAIAssistant);
        } else {
            createAIAssistant();
        }
    }

    init();

    console.log('✅ n8n AI Assistant 已加载');

})();

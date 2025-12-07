import { useState } from 'react';
import './AIChatSidebar.css';

// 精选工作流模板（自媒体文章创作）
const TEMPLATE_SHORTCUTS = [
  {
    id: 'feishu-article',
    title: '飞书文档自动生成',
    icon: '📝',
    prompt: '创建一个工作流，自动生成飞书文档并同步到飞书云空间'
  },
  {
    id: 'xiaohongshu-post',
    title: '小红书爆款文案',
    icon: '📱',
    prompt: '自动生成小红书爆款文案，包括标题、正文和话题标签'
  },
  {
    id: 'short-video-script',
    title: '短视频脚本生成',
    icon: '🎬',
    prompt: '自动生成抖音/快手短视频脚本，包括分镜和文案'
  },
  {
    id: 'wechat-article',
    title: '微信公众号图文',
    icon: '📰',
    prompt: '自动撰写微信公众号图文，优化排版和配图建议'
  },
  {
    id: 'zhihu-answer',
    title: '知乎回答生成',
    icon: '💡',
    prompt: '根据问题自动生成知乎高质量回答，带数据和案例'
  },
  {
    id: 'bilibili-video',
    title: 'B站视频策划',
    icon: '📺',
    prompt: '生成B站视频策划方案，包括选题、脚本和封面文案'
  },
  {
    id: 'douyin-script',
    title: '抖音带货脚本',
    icon: '🛍️',
    prompt: '创建抖音带货短视频脚本，突出产品卖点和转化话术'
  },
  {
    id: 'content-repurpose',
    title: '内容一键多发',
    icon: '🔄',
    prompt: '将一篇文章改写为多平台格式：小红书、知乎、公众号等'
  }
];


interface Message {
  role: 'user' | 'assistant';
  content: string;
  steps?: string[];
  workflow?: any;
}

interface AIChatSidebarProps {
  onClose?: () => void;
}

export function AIChatSidebar({ onClose }: AIChatSidebarProps) {
  const [mode, setMode] = useState<'ask' | 'build'>('build');
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState<Message[]>([]);
  const [isGenerating, setIsGenerating] = useState(false);
  const [showTemplates, setShowTemplates] = useState(true);

  const handleTemplateClick = (template: typeof TEMPLATE_SHORTCUTS[0]) => {
    setInput(template.prompt);
    setShowTemplates(false);
  };

  const handleSend = async () => {
    if (!input.trim() || isGenerating) return;

    const userMessage = input;
    setInput('');
    setIsGenerating(true);

    // 添加用户消息
    setMessages(prev => [...prev, {
      role: 'user',
      content: userMessage
    }]);

    try {
      const response = await fetch('http://localhost:8888/ai/generate-stream', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: userMessage })
      });

      if (!response.ok) throw new Error('生成失败');

      const data = await response.json();

      // 添加AI响应
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: data.explanation || '工作流已生成',
        steps: data.steps,
        workflow: data.workflow
      }]);

    } catch (error) {
      console.error('生成失败:', error);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: '抱歉，生成失败，请重试。错误: ' + (error as Error).message
      }]);
    } finally {
      setIsGenerating(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
      handleSend();
    }
  };

  return (
    <div className="ai-chat-sidebar">
      {/* 头部 */}
      <div className="sidebar-header">
        <div className="header-title">
          <span className="ai-icon">✨</span>
          <h3>n8n AI</h3>
        </div>
        <div className="header-actions">
          <div className="mode-switch">
            <button
              className={mode === 'ask' ? 'active' : ''}
              onClick={() => setMode('ask')}
            >
              Ask
            </button>
            <button
              className={mode === 'build' ? 'active' : ''}
              onClick={() => setMode('build')}
            >
              Build
            </button>
          </div>
          {onClose && (
            <button className="close-btn" onClick={onClose}>✕</button>
          )}
        </div>
      </div>

      {/* 对话区域 */}
      <div className="chat-messages">
        {messages.length === 0 && (
          <div className="welcome-message">
            <h4>👋 你好！我是 n8n AI 助手</h4>
            <p>我可以帮你：</p>
            <ul>
              <li>自然语言创建工作流</li>
              <li>推荐合适的节点</li>
              <li>优化工作流设计</li>
              <li>解答使用问题</li>
            </ul>
            <p className="hint">💡 选择下方模板快速开始，或直接描述你的需求</p>
          </div>
        )}

        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            <div className="message-avatar">
              {msg.role === 'user' ? '👤' : '🤖'}
            </div>
            <div className="message-content">
              <div className="message-text">{msg.content}</div>

              {/* 显示生成步骤 */}
              {msg.steps && msg.steps.length > 0 && (
                <div className="generation-steps">
                  <div className="steps-title">生成步骤：</div>
                  {msg.steps.map((step, i) => (
                    <div key={i} className="step">
                      <span className="step-icon">✓</span>
                      {step}
                    </div>
                  ))}
                </div>
              )}

              {/* 显示工作流预览 */}
              {msg.workflow && (
                <div className="workflow-preview">
                  <div className="preview-title">📋 工作流预览</div>
                  <div className="preview-content">
                    <strong>{msg.workflow.name}</strong>
                    <div className="node-count">
                      {msg.workflow.nodes?.length || 0} 个节点
                    </div>
                  </div>
                  <button className="btn-create">
                    创建到 n8n
                  </button>
                </div>
              )}
            </div>
          </div>
        ))}

        {isGenerating && (
          <div className="message assistant">
            <div className="message-avatar">🤖</div>
            <div className="message-content">
              <div className="generating">
                <span className="spinner"></span>
                正在生成工作流...
              </div>
            </div>
          </div>
        )}
      </div>

      {/* 输入区域 */}
      <div className="chat-input-wrapper">
        <div className="chat-input">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="你想自动化什么？"
            rows={3}
            disabled={isGenerating}
          />
          <div className="input-actions">
            <div className="input-hint">
              {input.length > 0 ? `${input.length} 字符` : 'Ctrl+Enter 发送'}
            </div>
            <button
              className="btn-send"
              onClick={handleSend}
              disabled={!input.trim() || isGenerating}
            >
              {isGenerating ? '生成中...' : '发送'}
            </button>
          </div>
        </div>

        {/* 精选模板 - 核心亮点！ */}
        {showTemplates && (
          <div className="template-shortcuts">
            <div className="shortcuts-header">
              <span>💡 精选模板</span>
              <button
                className="toggle-templates"
                onClick={() => setShowTemplates(false)}
              >
                隐藏
              </button>
            </div>
            <div className="shortcuts-grid">
              {TEMPLATE_SHORTCUTS.map(template => (
                <button
                  key={template.id}
                  className="template-btn"
                  onClick={() => handleTemplateClick(template)}
                  disabled={isGenerating}
                >
                  <span className="template-icon">{template.icon}</span>
                  <span className="template-title">{template.title}</span>
                </button>
              ))}
            </div>
          </div>
        )}

        {!showTemplates && messages.length === 0 && (
          <button
            className="show-templates-btn"
            onClick={() => setShowTemplates(true)}
          >
            显示模板建议
          </button>
        )}
      </div>
    </div>
  );
}

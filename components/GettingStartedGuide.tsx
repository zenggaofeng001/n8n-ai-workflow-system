
import React from 'react';
import CodeBlock from './CodeBlock';
import { InformationCircleIcon } from './Icons';
import ApiKeyInstructions from './ApiKeyInstructions';

const Step: React.FC<{ number: number; title: string; children: React.ReactNode }> = ({ number, title, children }) => (
  <div className="relative pl-12">
    <div className="absolute left-0 top-0 flex h-10 w-10 items-center justify-center rounded-full bg-cyan-500 text-white font-bold text-xl">
      {number}
    </div>
    <h4 className="text-xl font-bold text-white mb-3">{title}</h4>
    <div className="prose prose-sm prose-invert max-w-none text-gray-300 prose-p:my-2 prose-ul:my-2 prose-strong:text-gray-200 prose-code:text-amber-400 prose-code:bg-gray-700/50 prose-code:px-1.5 prose-code:py-0.5 prose-code:rounded">
      {children}
    </div>
  </div>
);

const dockerComposeContent = `
version: '3.8'

services:
  n8n:
    image: n8nio/n8n:latest
    container_name: n8n-main
    restart: always
    ports:
      - "5678:5678"
    environment:
      - N8N_HOST=localhost
      - N8N_PORT=5678
      - N8N_PROTOCOL=http
      # Add your n8n specific environment variables here
      # Example for community nodes:
      # - NODE_FUNCTION_ALLOW_EXTERNAL=n8n-nodes-lark
    volumes:
      - ./n8n_data:/home/node/.n8n
    depends_on:
      - n8n-mcp

  n8n-mcp:
    image: your-repo/n8n-mcp:latest # Replace with your actual MCP image
    container_name: n8n-mcp-service
    restart: always
    environment:
      - N8N_API_URL=http://n8n:5678
      - N8N_API_KEY=YOUR_N8N_API_KEY # Replace with your n8n API key
      - DOCKER_HOST=unix:///var/run/docker.sock
      - GEMINI_API_KEY=YOUR_GEMINI_API_KEY # Replace with your Gemini API key
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock

  watchtower:
    image: containrrr/watchtower
    container_name: watchtower
    restart: always
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
    command: --cleanup --interval 3600 # Check for updates every hour

  # Add other local services from your documentation here
  # e.g., redis, mysql, ollama, etc.
`;

const GettingStartedGuide: React.FC = () => {
  const userApiKey = "ZGF-N8NgeminiAPI:AQ.Ab8RN6LiGgk-iC1Yr_TTrOeWB3I8yl80nDRsZYVaA4FlcNILqQ";

  return (
    <div className="space-y-12">
      <p className="text-center text-gray-300">
        恭喜！您已经拥有了 `Gemini n8n-MCP` 的完整设计蓝图。本指南将指导您如何将这个强大的系统在您的本地电脑上付诸实践。
      </p>

      <div className="space-y-10">
        <Step number={1} title="环境设置 (安装)">
          <p>这是整个系统的基石。我们将使用 Docker Compose 来一键启动所有服务。</p>
          <p><strong>前提条件:</strong> 确保您的电脑上已安装 <a href="https://www.docker.com/products/docker-desktop/" target="_blank" rel="noopener noreferrer" className="text-teal-400 hover:underline">Docker Desktop</a> 并正在运行。</p>
          <ol className="list-decimal list-inside space-y-2 mt-4">
            <li>
              在您电脑的任意位置创建一个新文件夹，例如 `my-n8n-mcp`。
            </li>
            <li>
              在该文件夹中，创建一个名为 `docker-compose.yml` 的文件。
            </li>
            <li>
              将以下内容复制并粘贴到 `docker-compose.yml` 文件中。
              <CodeBlock language="yaml">{dockerComposeContent}</CodeBlock>
            </li>
            <li>
              <ApiKeyInstructions apiKey={userApiKey} />
            </li>
            <li>
              在您的终端中，导航到该文件夹，并运行以下命令来启动所有服务：
              <CodeBlock language="bash">docker-compose up -d</CodeBlock>
              <p>此命令将在后台启动 n8n 主服务、n8n-MCP 控制核心以及 Watchtower 自动更新服务。</p>
            </li>
          </ol>
        </Step>

        <Step number={2} title="访问并配置 n8n">
          <p>服务启动后，您现在可以访问您的 n8n 实例了。</p>
          <ol className="list-decimal list-inside space-y-2 mt-4">
            <li>
              打开您的浏览器，访问 <a href="http://localhost:5678" target="_blank" rel="noopener noreferrer" className="text-teal-400 hover:underline">http://localhost:5678</a>。
            </li>
            <li>
              首次访问时，请根据提示设置您的 n8n 管理员账户。
            </li>
            <li>
              进入 <strong>Settings → API</strong>，创建一个新的 API 密钥。将此密钥填入您 `docker-compose.yml` 文件中的 `N8N_API_KEY` 字段，然后重启服务 (`docker-compose restart`)。
            </li>
          </ol>
        </Step>

        <Step number={3} title="与 Gemini 智能体交互 (实战)">
          <p>现在，您可以在 n8n 内部与我（Gemini 智能体）进行交互了。最直接的方式是使用 `AI Agent` 节点。</p>
          <ol className="list-decimal list-inside space-y-2 mt-4">
            <li>
              在 n8n 画布中，创建一个新工作流。
            </li>
            <li>
              添加一个 `AI Agent` 节点。
            </li>
            <li>
              配置该节点：
              <ul>
                <li><strong>AI Model:</strong> 选择 `Gemini`。</li>
                <li><strong>API Endpoint:</strong> 指向您的 MCP 服务，即 `http://n8n-mcp-service:8000` (假设 MCP 服务在内部监听 8000 端口)。</li>
                <li><strong>Tools:</strong> 将 `n8n-MCP` 工具集暴露给此 Agent。</li>
              </ul>
            </li>
            <li>
              现在，您可以在 `AI Agent` 节点的输入框中用自然语言对我下达指令了。例如：
              <CodeBlock language="text">"你好，请帮我重启 redis-search-optimized 容器。"</CodeBlock>
              <p>我将调用 `mcp_docker_container_action` 工具，并向您反馈执行结果。</p>
            </li>
          </ol>
        </Step>

        <Step number={4} title="探索高级功能">
          <p>系统已准备就绪，您可以开始探索所有强大的功能了。</p>
          <ul>
            <li><strong>安装社区节点:</strong> 尝试对我说：“帮我搜索并安装一个用于操作飞书的社区节点”。</li>
            <li><strong>启用开发者模式:</strong> 如果您需要直接操作本地文件，可以参考“高级权限”部分的说明，在 `docker-compose.yml` 中为 `n8n-mcp` 服务添加相应的环境变量来启用开发者模式，并赋予其文件系统访问权限。<strong>请务必牢记相关的安全风险。</strong></li>
          </ul>
        </Step>
      </div>

      <div className="border-t border-cyan-500/30 pt-8 text-center">
        <h3 className="text-2xl font-bold text-white">开发完成，旅程开始</h3>
        <p className="text-gray-300 mt-2">
          恭喜您！您的个人智能化 DevOps 平台已搭建完成。现在，开始用自然语言探索自动化的无限可能吧！
        </p>
      </div>
    </div>
  );
};

export default GettingStartedGuide;

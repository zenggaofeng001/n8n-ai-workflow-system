
import React from 'react';
import CodeBlock from './CodeBlock';
import { KeyIcon } from './Icons';

interface ApiKeyInstructionsProps {
    apiKey: string;
}

const ApiKeyInstructions: React.FC<ApiKeyInstructionsProps> = ({ apiKey }) => {
    const dockerComposeContent = `
services:
  n8n-mcp:
    image: your-repo/n8n-mcp:latest
    container_name: n8n-mcp-service
    restart: always
    environment:
      - N8N_API_URL=http://n8n:5678
      - N8N_API_KEY=YOUR_N8N_API_KEY
      - DOCKER_HOST=unix:///var/run/docker.sock
      - GEMINI_API_KEY=${apiKey}
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
...
`;

    return (
        <div className="bg-yellow-900/20 border-2 border-dashed border-yellow-500/50 rounded-xl p-6 my-6">
            <div className="flex items-start">
                <div className="flex-shrink-0">
                    <KeyIcon className="h-8 w-8 text-yellow-400" />
                </div>
                <div className="ml-4">
                    <h4 className="text-lg font-bold text-yellow-300">关于您的 API 密钥</h4>
                    <p className="mt-2 text-sm text-yellow-200">
                        是的，您提供的密钥 <code className="font-mono text-amber-300">{apiKey.substring(0, 20)}...</code> 正是用于驱动此系统的 Gemini API 密钥。
                        请在您的 `docker-compose.yml` 文件中，找到 `n8n-mcp` 服务的 `environment` 部分，并将 `GEMINI_API_KEY` 设置为您的密钥，如下所示：
                    </p>
                    <div className="mt-4">
                        <CodeBlock language="yaml">{dockerComposeContent}</CodeBlock>
                    </div>
                    <p className="text-sm text-yellow-200">
                        我已经为您在上面的示例代码中填入了该密钥。请确保您的 `n8n` API 密钥也已正确配置。
                    </p>
                </div>
            </div>
        </div>
    );
};

export default ApiKeyInstructions;

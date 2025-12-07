
import React from 'react';
import { PlayIcon, StopIcon, TrashIcon, EllipsisVerticalIcon } from './Icons';

interface Container {
  name: string;
  id: string;
  image: string;
  ports: string;
  cpu: string;
  memory: string;
  memoryPercent: number;
  status: 'running' | 'stopped';
}

const containers: Container[] = [
    { name: 'crawl4ai-rovodev', id: '858f04014190', image: 'unclecode/crawl4ai:latest', ports: '11235:11235', cpu: '0.22%', memory: '272.2MB / 15.62GB', memoryPercent: 1.7, status: 'running' },
    { name: 'n8n-1', id: 'b3da07805059', image: 'n8nio/n8n:latest', ports: '5679:5678', cpu: '0.07%', memory: '368.1MB / 15.62GB', memoryPercent: 2.3, status: 'running' },
    { name: 'gemini-agent-service', id: '346bfa29847f', image: 'gemini-agent-service/gemini-agent-s', ports: '8010:8000', cpu: '0.09%', memory: '64.84MB / 15.62GB', memoryPercent: 0.41, status: 'running' },
    { name: 'mysql-weve-fixed', id: 'deb79d1acba3', image: 'mysql:8.0', ports: '3308:3306', cpu: '0.35%', memory: '399.2MB / 15.62GB', memoryPercent: 2.5, status: 'running' },
    { name: 'zgf001-n8n', id: '-', image: 'n8n-workflow', ports: '-', cpu: '0.63%', memory: '72.99MB / 3.59GB', memoryPercent: 6.13, status: 'running' },
    { name: 'redis-search-optimized', id: '1c874eb6d390', image: 'redis:7-alpine', ports: '6380:6379', cpu: '0.37%', memory: '4.65MB / 600MB', memoryPercent: 0.78, status: 'running' },
    { name: 'ollama', id: 'a4c2e1b9f8d7', image: 'ollama/ollama:latest', ports: '11434:11434', cpu: '0.51%', memory: '4.2GB / 15.62GB', memoryPercent: 26.9, status: 'running' },
    { name: 'zgf001-searxng-service', id: '615a5ef564b5', image: 'searxng/searxng:latest', ports: '8090:8080', cpu: '0%', memory: '6.35MB / 15.62GB', memoryPercent: 0.04, status: 'running' },
];

const ContainerRow: React.FC<{ container: Container }> = ({ container }) => (
    <div className="grid grid-cols-12 gap-x-4 items-center px-4 py-3 border-b border-gray-700/50 text-sm hover:bg-gray-700/20 transition-colors">
        <div className="col-span-3 flex items-center">
            <span className={`h-2.5 w-2.5 rounded-full mr-3 ${container.status === 'running' ? 'bg-green-400' : 'bg-gray-500'}`}></span>
            <span className="font-mono text-gray-200">{container.name}</span>
        </div>
        <div className="col-span-2 font-mono text-gray-400 truncate">{container.id}</div>
        <div className="col-span-2">
            <a href="#" className="font-mono text-cyan-400 hover:underline truncate">{container.image}</a>
        </div>
        <div className="col-span-1 font-mono text-gray-300">{container.ports}</div>
        <div className="col-span-1 font-mono text-gray-300 text-right">{container.cpu}</div>
        <div className="col-span-2 flex items-center">
            <span className="font-mono text-gray-300 mr-2">{container.memory}</span>
            <div className="w-full bg-gray-600 rounded-full h-1.5">
                <div className="bg-cyan-500 h-1.5 rounded-full" style={{ width: `${container.memoryPercent}%` }}></div>
            </div>
        </div>
        <div className="col-span-1 flex items-center justify-end space-x-2 text-gray-400">
            <button className="hover:text-white transition-colors p-1 rounded-md hover:bg-gray-600">
                {container.status === 'running' ? <StopIcon className="h-4 w-4" /> : <PlayIcon className="h-4 w-4" />}
            </button>
            <button className="hover:text-white transition-colors p-1 rounded-md hover:bg-gray-600">
                <EllipsisVerticalIcon className="h-4 w-4" />
            </button>
            <button className="hover:text-red-500 transition-colors p-1 rounded-md hover:bg-gray-600">
                <TrashIcon className="h-4 w-4" />
            </button>
        </div>
    </div>
);

const LocalResources: React.FC = () => {
  return (
    <div className="space-y-6">
      <p className="text-gray-300">
        n8n-MCP 的强大之处在于它能将本地运行的 Docker 容器作为工作流的“免费”资源进行整合和利用。这些本地服务无需外部 API 密钥，提供了强大的数据处理、内容抓取和 AI 推理能力，极大地扩展了 n8n 的功能边界。
      </p>
      <div className="bg-gray-800/50 border border-gray-700 rounded-xl overflow-hidden shadow-lg">
        <div className="grid grid-cols-12 gap-x-4 items-center px-4 py-2 bg-gray-800 text-xs font-semibold text-gray-400 uppercase border-b border-gray-700">
            <div className="col-span-3">Name</div>
            <div className="col-span-2">Container ID</div>
            <div className="col-span-2">Image</div>
            <div className="col-span-1">Port(s)</div>
            <div className="col-span-1 text-right">CPU (%)</div>
            <div className="col-span-2">Memory usage / Limit</div>
            <div className="col-span-1 text-right">Actions</div>
        </div>
        <div>
            {containers.map(c => <ContainerRow key={c.id} container={c} />)}
        </div>
      </div>
      <p className="text-sm text-gray-400">
        如上所示，像 <code className="font-mono text-cyan-400">crawl4ai-rovodev</code> (网页抓取)、<code className="font-mono text-cyan-400">mysql-weve-fixed</code> (数据库)、<code className="font-mono text-cyan-400">zgf001-searxng-service</code> (网络搜索) 和 <code className="font-mono text-cyan-400">ollama</code> (本地大语言模型) 等容器，都可以被 Gemini 智能体发现并编排进 n8n 工作流中，实现复杂的、无依赖的自动化任务。
      </p>
    </div>
  );
};

export default LocalResources;


import React from 'react';
import { InformationCircleIcon, WrenchScrewdriverIcon } from './Icons';

const McpInstanceConnect: React.FC = () => {
  return (
    <div className="space-y-8">
      <p className="text-gray-300">
        你现在可以在实例层面启用MCP连接，让兼容MCP的AI平台通过单一oAuth安全连接访问所有选定的工作流程。一旦连接，这些平台可以直接从各自的接口发现并交互你的工作流程，因此你可以在不切换上下文的情况下观察、查询并触发n8n的工作流程。
      </p>
      
      <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
        <div className="flex items-start">
          <div className="flex-shrink-0">
            <WrenchScrewdriverIcon className="h-6 w-6 text-cyan-400" />
          </div>
          <div className="ml-4">
            <h4 className="text-lg font-bold text-white">如何启用：</h4>
            <p className="mt-1 text-sm text-gray-400">要通过实例级 MCP 连接启用工作流，必须同时在您的实例和每个工作流中进行设置。</p>
            <ul className="mt-4 space-y-2 text-sm list-decimal list-inside">
              <li>要在您的n8n实例中开启此功能，请进入实例的设置页面，并将 <code className="text-amber-400 bg-amber-900/30 px-1.5 py-0.5 rounded">启用MCP访问</code> 开关切换为开启。</li>
              <li>要允许访问单个工作流程，请进入每个工作流程的设置，并将 <code className="text-amber-400 bg-amber-900/30 px-1.5 py-0.5 rounded">MCP中可用</code> 开关切换为开启。</li>
            </ul>
          </div>
        </div>
      </div>

      <div className="bg-yellow-900/20 border border-yellow-500/30 rounded-xl p-6">
        <div className="flex items-start">
          <div className="flex-shrink-0">
            <InformationCircleIcon className="h-6 w-6 text-yellow-400" />
          </div>
          <div className="ml-4">
            <h4 className="text-lg font-bold text-yellow-300">请记住：</h4>
            <ul className="mt-2 space-y-2 text-sm text-yellow-200 list-disc list-inside">
              <li>为了保持访问有序且易于审计，建议在代表组织连接时使用工作区或团队账户。</li>
              <li>所有连接到你实例MCP的平台都可以访问你已启用的每个工作流程。目前，你无法限制单个工作流程访问特定平台。</li>
            </ul>
          </div>
        </div>
      </div>

      <div>
        <h4 className="text-lg font-semibold text-white">保持同步的重要性</h4>
        <p className="text-gray-400 mt-2 text-sm">
          该功能简化了集成，并提升了支持MCP的AI平台间的可见性。为了充分利用这些高级功能，n8n-mcp 必须与 <a href="https://n8n.io/" target="_blank" rel="noopener noreferrer" className="text-teal-400 hover:text-teal-300 underline">n8n.io 官方文档</a> 保持同步，精通所有官方及社区节点的使用，并持续跟进最新功能和MCP更新。
        </p>
      </div>
    </div>
  );
};

export default McpInstanceConnect;

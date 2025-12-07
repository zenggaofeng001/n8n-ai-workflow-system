
import React from 'react';
import CodeBlock from './CodeBlock';

const CommunityNodeIntegration: React.FC = () => {
  return (
    <div className="space-y-8">
      <p className="text-gray-300">
        为了将 n8n 的能力扩展到极致，打通并利用庞大的社区节点生态是关键一步。作为您的 Gemini 智能体，我将具备搜索、推荐并协助安装这些社区节点的能力，为您的工作流提供无限可能。
      </p>

      <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
        <h4 className="text-lg font-bold text-white mb-3">AI 驱动的社区节点管理</h4>
        <p className="text-sm text-gray-400 mb-4">
          我将通过新增的 MCP 工具，为您提供一站式的社区节点解决方案：
        </p>
        <ul className="space-y-4 text-sm">
          <li className="flex items-start">
            <span className="text-cyan-400 mr-3 mt-1">&#10148;</span>
            <div>
              <strong className="text-gray-200">智能搜索与推荐:</strong> 当您提出一个官方节点无法满足的需求时（例如“我需要一个能连接到飞书的节点”），我会自动搜索 n8n 社区市场。
              <CodeBlock language="bash">{`> AI, find a node for Lark/Feishu.
Gemini: Searching community nodes... Found 'n8n-nodes-lark'.`}</CodeBlock>
            </div>
          </li>
          <li className="flex items-start">
            <span className="text-cyan-400 mr-3 mt-1">&#10148;</span>
            <div>
              <strong className="text-gray-200">一键安装:</strong> 在征得您的同意后，我将调用工具，通过修改 n8n 容器的环境变量并触发重启，来为您自动安装所需的社区节点。
              <CodeBlock language="bash">{`> AI, install n8n-nodes-lark.
Gemini: This will add the node to your n8n instance and restart it. Proceed? (Y/n)`}</CodeBlock>
            </div>
          </li>
        </ul>
      </div>

      <div>
        <h4 className="text-lg font-semibold text-white">所需的新增 MCP 工具</h4>
        <p className="text-gray-400 mt-2 mb-4 text-sm">
          为实现此功能，n8n-MCP 工具集需要扩展以下工具：
        </p>
        <div className="grid md:grid-cols-2 gap-4 text-sm">
            <div className="bg-gray-900/50 border border-gray-700 rounded-lg p-4">
                <p className="font-mono text-cyan-400">search_community_nodes</p>
                <p className="text-gray-400 mt-1">根据关键词在 n8n 社区市场中搜索节点。</p>
            </div>
            <div className="bg-gray-900/50 border border-gray-700 rounded-lg p-4">
                <p className="font-mono text-cyan-400">install_community_node</p>
                <p className="text-gray-400 mt-1">将指定的社区节点包名添加到 n8n 容器的环境变量中，并执行重启以完成安装。</p>
            </div>
        </div>
      </div>
    </div>
  );
};

export default CommunityNodeIntegration;

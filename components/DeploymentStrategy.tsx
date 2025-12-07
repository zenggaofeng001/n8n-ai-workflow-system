
import React from 'react';
import { CubeIcon, GlobeAltIcon, ComputerDesktopIcon, ShieldCheckIcon } from './Icons';

const StrategyCard: React.FC<{
  title: string;
  icon: React.ReactNode;
  children: React.ReactNode;
  pros: string[];
  cons: string[];
}> = ({ title, icon, children, pros, cons }) => (
  <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6 flex flex-col">
    <div className="flex items-center mb-4">
      <div className="bg-gray-900 p-3 rounded-lg mr-4 border border-gray-600">{icon}</div>
      <h4 className="text-xl font-bold text-white">{title}</h4>
    </div>
    <p className="text-sm text-gray-400 mb-6 flex-grow">{children}</p>
    <div className="text-xs">
      <h5 className="font-semibold text-green-400 mb-2">优点 (Pros)</h5>
      <ul className="space-y-1 list-disc list-inside text-gray-300">
        {pros.map((pro, i) => <li key={i}>{pro}</li>)}
      </ul>
      <h5 className="font-semibold text-red-400 mt-4 mb-2">缺点 (Cons)</h5>
      <ul className="space-y-1 list-disc list-inside text-gray-300">
        {cons.map((con, i) => <li key={i}>{con}</li>)}
      </ul>
    </div>
  </div>
);

const DeploymentStrategy: React.FC = () => {
  return (
    <div className="space-y-12">
      <p className="text-center text-gray-400">
        关于智能体的部署方式，这是一个关乎安全、性能和可维护性的核心架构决策。作为您的专业AI助手，我分析了以下几种方案并提供我的专业意见。
      </p>
      <div className="grid md:grid-cols-2 gap-8">
        <StrategyCard
          title="方案A: Docker容器"
          icon={<CubeIcon className="h-6 w-6 text-cyan-400" />}
          pros={["服务解耦，可独立更新和扩展", "安全性高，可作为访问Docker和n8n的受控代理", "环境隔离，不影响n8n主服务性能"]}
          cons={["架构复杂度稍高，增加了一个网络通信环节"]}
        >
          将 n8n-MCP 作为一个独立的、安全的 Docker 容器运行。它是连接 Gemini、n8n 和 Docker Engine 的核心桥梁。
        </StrategyCard>
        <StrategyCard
          title="方案B: 嵌入n8n"
          icon={<CubeIcon className="h-6 w-6 text-green-400" />}
          pros={["部署简单，与n8n紧密集成", "天然具备工作流上下文感知能力"]}
          cons={["存在严重安全风险（节点直接访问Docker）", "资源竞争，可能影响工作流执行性能", "更新和维护与n8n强耦合"]}
        >
          通过自定义节点或 AI Agent 节点，将 MCP 的逻辑直接植入到 n8n 工作流实例中。
        </StrategyCard>
        <StrategyCard
          title="方案C: 浏览器应用"
          icon={<GlobeAltIcon className="h-6 w-6 text-indigo-400" />}
          pros={["可提供丰富的UI和交互体验"]}
          cons={["无法直接访问本地Docker和n8n服务", "存在严重的安全和跨域（CORS）问题", "仍需一个后端服务，回归方案A"]}
        >
          构建一个纯前端应用作为控制中心，用户在浏览器中输入指令。
        </StrategyCard>
        <StrategyCard
          title="方案D: 桌面应用"
          icon={<ComputerDesktopIcon className="h-6 w-6 text-purple-400" />}
          pros={["可直接访问本地系统资源", "可构建功能强大的原生UI"]}
          cons={["分发和更新困难，可移植性差", "对于以API为核心的控制服务而言，属于过度设计"]}
        >
          使用 Electron 等技术开发一个独立的桌面应用程序。
        </StrategyCard>
      </div>
      <div className="border-t border-cyan-500/30 pt-8">
        <div className="bg-gray-800 border border-cyan-500/50 rounded-xl p-6 shadow-lg shadow-cyan-500/10">
            <div className="flex items-center mb-4">
                <ShieldCheckIcon className="h-10 w-10 text-cyan-400 mr-4" />
                <div>
                    <h3 className="text-2xl font-bold text-white">专业意见：推荐采用混合式部署架构</h3>
                    <p className="text-cyan-300">兼顾安全、性能与用户体验的最佳实践</p>
                </div>
            </div>
            <p className="text-gray-300 mb-4">
                综合评估所有方案，我建议采用一种结合了 <strong>方案A (Docker容器)</strong> 和 <strong>方案B (嵌入n8n)</strong> 优点的混合式架构。这是最安全、最灵活且功能最强大的部署策略。
            </p>
            <ol className="list-decimal list-inside space-y-3 text-gray-300">
                <li>
                    <strong>核心控制层 (n8n-MCP Docker容器):</strong> 这是整个系统的大脑和安全网关。它作为一个独立的Docker服务运行，是唯一有权直接访问 Docker Engine API 和 n8n 管理API的组件。所有敏感操作都在这个受控环境中执行。
                </li>
                <li>
                    <strong>交互层 (n8n嵌入式节点):</strong> 在n8n工作流中，我们使用一个轻量级的自定义节点（如 `MCP Client Node`）。此节点的唯一职责是捕获用户的自然语言指令，并通过安全的API调用将其发送给核心控制层。它本身不包含任何敏感逻辑或系统访问权限，从而解决了直接嵌入带来的安全风险。
                </li>
                <li>
                    <strong>管理与文档 (浏览器应用):</strong> 当前您正在浏览的这个Web应用，作为项目的文档、高级配置和监控仪表盘。它通过与核心控制层的API交互来展示信息和执行管理任务，实现了读写分离和关注点分离。
                </li>
            </ol>
            <p className="mt-6 text-sm text-cyan-200 bg-cyan-900/30 border border-cyan-500/30 p-4 rounded-lg">
                <strong>结论:</strong> 这种分层架构将强大的控制能力（Docker服务）与无缝的用户体验（n8n内部交互）完美结合，同时通过独立的控制核心确保了整个系统的安全性和稳定性。
            </p>
        </div>
      </div>
    </div>
  );
};

export default DeploymentStrategy;

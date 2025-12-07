
import React, { useState, useEffect, useRef } from 'react';
import Section from './components/Section';
import { CheckCircleIcon, CubeIcon, DocumentTextIcon, LightBulbIcon, RocketLaunchIcon, WrenchScrewdriverIcon, SparklesIcon, ArrowsRightLeftIcon, ServerStackIcon, CircleStackIcon, ClipboardDocumentListIcon, ArrowPathIcon, CpuChipIcon, RectangleStackIcon, PuzzlePieceIcon, ExclamationTriangleIcon, ClockIcon, ChevronDownIcon, CommandLineIcon } from './components/Icons';
import Synergy from './components/Synergy';
import McpInstanceConnect from './components/McpInstanceConnect';
import LocalResources from './components/LocalResources';
import McpTools from './components/McpTools';
import SystemPrompt from './components/SystemPrompt';
import SyncAndGuidelines from './components/SyncAndGuidelines';
import DeploymentStrategy from './components/DeploymentStrategy';
import WorkflowGeneration from './components/WorkflowGeneration';
import CommunityNodeIntegration from './components/CommunityNodeIntegration';
import AdvancedPermissions from './components/AdvancedPermissions';
import Changelog from './components/Changelog';
import GettingStartedGuide from './components/GettingStartedGuide';
import { AIChatSidebar } from './components/AIChatSidebar';

const App: React.FC = () => {
  const [isDropdownOpen, setIsDropdownOpen] = useState(false);
  const [isAISidebarOpen, setIsAISidebarOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setIsDropdownOpen(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    return () => {
      document.removeEventListener("mousedown", handleClickOutside);
    };
  }, [dropdownRef]);

  const architectureComponents = [
    { name: 'Gemini 智能体', role: '自然语言解析和工具调用决策。将中文指令转化为 MCP 函数调用。', env: 'Google AI Studio/Gemini API' },
    { name: 'n8n-MCP 核心版', role: '核心控制桥梁。封装 n8n API 和 Docker API，提供结构化工具集。', env: 'Docker 容器 (例如 zgf001-n8n)' },
    { name: 'n8n 工作流实例', role: '自动化执行环境。部署在 Docker 上的核心 n8n 应用。', env: 'Docker 容器 (例如 n8n-setup, 端口 5678)' },
    { name: 'Docker Engine', role: '底层服务层。托管所有 n8n 依赖和扩展服务容器。', env: '本地电脑/服务器' },
  ];

  const implementationPlan = [
    { phase: '阶段 1 (核心)', task: 'n8n 工作流 CRUD 链路: 搭建 Gemini -> MCP -> n8n API 的核心链路，确保 n8n 5678 端口的节点生成、添加、删除、参数修改功能。', validation: 'n8n_update_partial_workflow 增量更新的稳定性和精度。' },
    { phase: '阶段 2 (Docker)', task: 'Docker 控制模块实现: 在 MCP 核心中实现与 Docker Engine 的安全连接，并实现 mcp_docker_update_env 和 mcp_docker_container_action 两个关键工具。', validation: 'mcp_docker_update_env 对 n8n 容器环境变量修改的持久性。' },
    { phase: '阶段 3 (集成)', task: '嵌入式与服务协同: 部署 n8n 端的 AI Agent 或 MCP Client 节点，实现 Gemini 的嵌入式控制。验证通过自然语言修改环境变量并配置 n8n 节点的完整协同场景。', validation: '自然语言解析的鲁棒性，以及安全回退机制的有效性。' }
  ];

  const risks = [
    { risk: 'Docker 与文件系统控制的安全问题', impact: '赋予 AI 对底层系统的控制权，可能导致数据丢失或系统不稳定。', mitigation: '引入“开发者模式”，默认关闭。所有高风险操作（如执行shell命令、文件写入）必须经过用户二次确认，并限制在预设安全目录内。' },
    { risk: '嵌入式控制的上下文丢失', impact: 'n8n 嵌入式界面可能限制 Gemini 的上下文窗口，导致复杂的流程指令被遗忘。', mitigation: '依赖 n8n-MCP 持续追踪工作流的 workflowId 和 executionId，确保 AI Agent 始终能访问到完整的工作流状态。' }
  ];

  const mainNavLinks = [
    { id: 'getting-started', title: '安装与实战' },
    { id: 'overview', title: '概述' },
    { id: 'deployment', title: '部署策略' },
    { id: 'architecture', title: '架构' },
    { id: 'implementation', title: '实施计划' },
    { id: 'feasibility', title: '可行性评估' },
    { id: 'changelog', title: '版本历史' },
  ];

  const featureNavLinks = [
    { id: 'permissions', title: '高级权限' },
    { id: 'local-resources', title: '本地资源' },
    { id: 'community-nodes', title: '社区节点' },
    { id: 'workflow-gen', title: '工作流生成' },
    { id: 'mcp-tools', title: 'MCP工具集' },
    { id: 'system-prompt', title: '系统提示词' },
    { id: 'sync', title: '同步与准则' },
    { id: 'synergy', title: '生态协同' },
    { id: 'mcp-connect', title: '实例级连接' },
  ];

  return (
    <div className="min-h-screen bg-gray-900">
      <header className="sticky top-0 z-30 bg-gray-900/70 backdrop-blur-lg border-b border-gray-700/50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <LightBulbIcon className="h-8 w-8 text-cyan-400" />
              <span className="ml-3 text-xl font-bold text-white">n8n-MCP</span>
              <button
                onClick={() => setIsAISidebarOpen(!isAISidebarOpen)}
                className="ml-4 px-3 py-1.5 bg-purple-600 hover:bg-purple-700 text-white text-sm rounded-md transition-colors flex items-center gap-2"
                title="打开AI助手 (Ctrl+Shift+A)"
              >
                <SparklesIcon className="h-4 w-4" />
                AI助手
              </button>
            </div>
            <nav className="hidden md:flex items-center space-x-6">
              {mainNavLinks.map(link => (
                <a key={link.id} href={`#${link.id}`} className="text-sm font-medium text-gray-300 hover:text-cyan-400 transition-colors">{link.title}</a>
              ))}
              <div className="relative" ref={dropdownRef}>
                <button
                  onClick={() => setIsDropdownOpen(!isDropdownOpen)}
                  className="flex items-center text-sm font-medium text-gray-300 hover:text-cyan-400 transition-colors"
                >
                  功能详情
                  <ChevronDownIcon className={`h-4 w-4 ml-1 transition-transform ${isDropdownOpen ? 'rotate-180' : ''}`} />
                </button>
                {isDropdownOpen && (
                  <div className="absolute right-0 mt-2 w-48 bg-gray-800 border border-gray-700 rounded-md shadow-lg z-40">
                    <div className="py-1">
                      {featureNavLinks.map(link => (
                        <a
                          key={link.id}
                          href={`#${link.id}`}
                          onClick={() => setIsDropdownOpen(false)}
                          className="block px-4 py-2 text-sm text-gray-300 hover:bg-gray-700 hover:text-cyan-400"
                        >
                          {link.title}
                        </a>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </nav>
          </div>
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-12 md:py-20">
        <div className="text-center mb-16">
          <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight text-white mb-4">
            <span className="block">Gemini 驱动的 n8n 智能工作流控制器</span>
            <span className="block text-cyan-400">(n8n-MCP)</span>
          </h1>
          <p className="text-lg text-gray-400">开发可行性文档 (Development Feasibility Document)</p>
          <p className="mt-2 text-sm text-gray-500">版本: 5.1 (API Key Integration) | 日期: {new Date().toLocaleDateString()}</p>
        </div>

        <Section id="getting-started" title="安装与实战指南" icon={<CommandLineIcon className="h-6 w-6 text-cyan-400" />}>
          <GettingStartedGuide />
        </Section>

        <Section id="overview" title="概述与核心使命" icon={<DocumentTextIcon className="h-6 w-6 text-cyan-400" />}>
          <p>本项目旨在开发一个基于 Google Gemini 模型的 <strong>Gemini 智能体应用</strong>。其核心使命是将复杂的 n8n 工作流开发和 Docker 服务运维，转化为嵌入式、自然语言驱动的交互体验。</p>
          <p>应用将通过 <strong>Gemini N8N 智能控制核心版 (n8n-MCP)</strong> 实现双重控制：直接操作 n8n 工作流的节点级逻辑，以及操作本地 Docker 的服务级环境，从而极大提升 n8n 用户的开发效率和系统灵活性。</p>
        </Section>

        <Section id="deployment" title="专业意见：部署策略" icon={<CpuChipIcon className="h-6 w-6 text-cyan-400" />}>
          <DeploymentStrategy />
        </Section>

        <Section id="architecture" title="部署与架构" icon={<CubeIcon className="h-6 w-6 text-cyan-400" />}>
          <p>基于上述专业意见，我们采用混合式架构，将 Gemini 的推理能力与 n8n 的自动化执行环境紧密结合。</p>
          <h4 className="font-bold text-lg text-white mt-8 mb-4">部署架构概览</h4>
          <div className="mt-4 border border-gray-700 rounded-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-700">
                <thead className="bg-gray-800">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">组件名称</th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">核心职责</th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">部署环境/端口</th>
                  </tr>
                </thead>
                <tbody className="bg-gray-800/50 divide-y divide-gray-700">
                  {architectureComponents.map((component) => (
                    <tr key={component.name} className="hover:bg-gray-700/50 transition-colors">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-200">{component.name}</td>
                      <td className="px-6 py-4 whitespace-normal text-sm text-gray-300">{component.role}</td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-400 font-mono">{component.env}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </Section>

        <Section id="permissions" title="高级权限与安全考量" icon={<ExclamationTriangleIcon className="h-6 w-6 text-cyan-400" />}>
          <AdvancedPermissions />
        </Section>

        <Section id="local-resources" title="利用本地资源：Docker 容器化服务" icon={<CircleStackIcon className="h-6 w-6 text-cyan-400" />}>
          <LocalResources />
        </Section>

        <Section id="community-nodes" title="社区节点集成" icon={<PuzzlePieceIcon className="h-6 w-6 text-cyan-400" />}>
          <CommunityNodeIntegration />
        </Section>

        <Section id="workflow-gen" title="工作流生成与模板集成" icon={<RectangleStackIcon className="h-6 w-6 text-cyan-400" />}>
          <WorkflowGeneration />
        </Section>

        <Section id="mcp-tools" title="可用的 MCP 工具集" icon={<WrenchScrewdriverIcon className="h-6 w-6 text-cyan-400" />}>
          <McpTools />
        </Section>

        <Section id="system-prompt" title="核心系统提示词" icon={<ClipboardDocumentListIcon className="h-6 w-6 text-cyan-400" />}>
          <SystemPrompt />
        </Section>

        <Section id="sync" title="自动更新与核心准则" icon={<ArrowPathIcon className="h-6 w-6 text-cyan-400" />}>
          <SyncAndGuidelines />
        </Section>

        <Section id="synergy" title="生态协同：n8n-mcp 与 n8n-workflow" icon={<ArrowsRightLeftIcon className="h-6 w-6 text-cyan-400" />}>
          <Synergy />
        </Section>

        <Section id="mcp-connect" title="实例级MCP连接 (测试版)" icon={<ServerStackIcon className="h-6 w-6 text-cyan-400" />}>
          <McpInstanceConnect />
        </Section>

        <Section id="implementation" title="开发与实施计划" icon={<RocketLaunchIcon className="h-6 w-6 text-cyan-400" />}>
          <div className="mt-4 border border-gray-700 rounded-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-700">
                <thead className="bg-gray-800">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">阶段</th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">核心任务</th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">重点验证</th>
                  </tr>
                </thead>
                <tbody className="bg-gray-800/50 divide-y divide-gray-700">
                  {implementationPlan.map((item) => (
                    <tr key={item.phase} className="hover:bg-gray-700/50 transition-colors">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-200">{item.phase}</td>
                      <td className="px-6 py-4 whitespace-normal text-sm text-gray-300">{item.task}</td>
                      <td className="px-6 py-4 whitespace-normal text-sm text-gray-300">{item.validation}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </Section>

        <Section id="feasibility" title="可行性与风险评估" icon={<CheckCircleIcon className="h-6 w-6 text-cyan-400" />}>
          <h4 className="font-bold text-lg text-white mb-4">5.1. 技术可行性</h4>
          <ul className="list-disc pl-6 space-y-2 marker:text-cyan-400">
            <li><strong>高可行性:</strong> 核心难点——节点知识和 API 封装已由 n8n-MCP 解决。Gemini 负责复杂的自然语言解析和工具调用决策。</li>
            <li><strong>Gemini 优势:</strong> Gemini 的复杂推理能力非常适合多步骤指令（如：[1] 修改 Docker 环境变量 [2] 重启容器 [3] 配置 n8n 节点）。</li>
          </ul>

          <h4 className="font-bold text-lg text-white mt-8 mb-4">5.2. 主要风险与缓解</h4>
          <div className="mt-4 border border-gray-700 rounded-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-700">
                <thead className="bg-gray-800">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">风险</th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">影响</th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-cyan-400 uppercase tracking-wider">缓解措施</th>
                  </tr>
                </thead>
                <tbody className="bg-gray-800/50 divide-y divide-gray-700">
                  {risks.map((item) => (
                    <tr key={item.risk} className="hover:bg-gray-700/50 transition-colors">
                      <td className="px-6 py-4 whitespace-normal text-sm font-medium text-gray-200">{item.risk}</td>
                      <td className="px-6 py-4 whitespace-normal text-sm text-gray-300">{item.impact}</td>
                      <td className="px-6 py-4 whitespace-normal text-sm text-gray-300">{item.mitigation}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <h4 className="font-bold text-xl text-white mt-8 mb-4">最终结论</h4>
          <p><strong>项目可行。</strong> Gemini 智能体应用与 Docker 的深度集成方案在技术、操作和经济层面均具备高度可行性。该增强将使 n8n-MCP 从一个工作流自动化工具，演变为一个智能化的 DevOps 控制平台，具备强大的市场竞争力和应用价值。建议按计划推进开发，并优先完善安全与权限控制机制。</p>
        </Section>

        <Section id="changelog" title="版本历史" icon={<ClockIcon className="h-6 w-6 text-cyan-400" />}>
          <Changelog />
        </Section>
      </main>

      <footer className="border-t border-gray-800 mt-16">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 text-center text-sm text-gray-500">
          <p>&copy; {new Date().getFullYear()} Gemini n8n-MCP Project. All Rights Reserved.</p>
        </div>
      </footer>

      {/* AI 侧边栏 */}
      {isAISidebarOpen && (
        <AIChatSidebar onClose={() => setIsAISidebarOpen(false)} />
      )}
    </div>
  );
};

export default App;

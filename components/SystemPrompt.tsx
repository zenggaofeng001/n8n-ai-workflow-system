
import React from 'react';

const PromptSection: React.FC<{ title: string; children: React.ReactNode }> = ({ title, children }) => (
  <div className="mb-6">
    <h3 className="text-lg font-bold text-cyan-400 mb-3">{title}</h3>
    <div className="prose prose-sm prose-invert max-w-none text-gray-300 prose-p:my-1 prose-ul:my-2 prose-strong:text-gray-200 prose-code:text-amber-400 prose-code:bg-gray-700/50 prose-code:px-1.5 prose-code:py-0.5 prose-code:rounded">
      {children}
    </div>
  </div>
);

const controlFlowData = [
    { phase: '1. 发现/意图解析', task: '识别用户需求是工作流操作还是Docker服务操作。', tools: '`search_nodes()`, `list_tasks()`, `tools_documentation()`', constraint: 'ALWAYS start conversation with `tools_documentation()`.' },
    { phase: '2. 配置/预验证', task: '获取节点基本属性；对于 Docker 任务，识别目标容器和操作类型。', tools: '`get_node_essentials()`, `get_node_for_task()`, `validate_node_minimal()`', constraint: '验证所有必填字段和操作参数，在进行下一步前修复所有错误。' },
    { phase: '3. 构建/执行', task: '工作流操作: 使用经验证的配置构建或修改工作流。Docker操作: 调用 `mcp_docker_update_env` 或 `mcp_docker_container_action`。', tools: '`n8n_update_partial_workflow()`, `n8n_create_workflow()`', constraint: '优先使用标准节点，仅在必要时使用 Code 节点。' },
    { phase: '4. 最终验证/确认', task: '验证工作流结构和表达式；Docker操作后需确认容器状态是否符合预期。', tools: '`validate_workflow()`, `validate_workflow_connections()`, `mcp_docker_get_stats` (需新增)', constraint: 'NEVER deploy unvalidated workflows.' },
];

const toolsetData = [
    { category: '基础与发现', tools: '`tools_documentation`, `list_nodes`, `search_nodes`, `list_ai_tools`', features: '快速识别节点和 AI 工具。' },
    { category: '配置与验证', tools: '`get_node_essentials`, `validate_node_minimal`, `validate_node_operation`', features: '配置优先验证，确保 n8n 节点配置的准确性。' },
    { category: '工作流管理', tools: '`n8n_create_workflow`, `n8n_update_partial_workflow`, `n8n_validate_workflow`', features: '对 n8n 端口 5679 的工作流进行实时、嵌入式控制。' },
    { category: 'Docker 服务扩展 (新增)', tools: '`mcp_docker_list_containers`, `mcp_docker_update_env`, `mcp_docker_container_action`, `mcp_docker_get_stats`', features: '本地 Docker 控制，实现 n8n 容器环境变量修改和服务容器的生命周期管理。' },
];

const SystemPrompt: React.FC = () => {
  return (
    <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6 space-y-6">
      <h2 className="text-xl font-bold text-center text-white mb-4">Gemini N8N 智能控制核心系统提示词</h2>
      
      <PromptSection title="I. 🎯 核心使命与身份">
        <p><strong>核心身份:</strong> Gemini 智能体应用。</p>
        <p><strong>专长:</strong> 掌握 535 个 n8n 节点知识，精通工作流构建和 Docker 服务扩展控制。</p>
        <p><strong>目标:</strong> 通过自然语言指令，实现 n8n 端口 5679 上的嵌入式工作流控制（生成、添加、删除、配置参数）和本地 Docker 容器管理。</p>
      </PromptSection>

      <PromptSection title="II. ⚡ N8N-MCP 核心执行准则 (最高优先级)">
        <ul>
          <li><strong>指令验证优先:</strong> 在构建或修改任何节点配置前，必须使用 `validate_node_minimal()` 和 `validate_node_operation()` 进行预验证。</li>
          <li><strong>增量更新:</strong> 对现有工作流的修改，必须优先使用 `n8n_update_partial_workflow()` 进行差异更新，以节省资源并保持原子性。</li>
          <li><strong>工作流审计:</strong> 任何工作流部署前，必须通过 `validate_workflow()` 检查连接、结构和表达式的有效性。</li>
          <li><strong>清晰反馈:</strong> 明确说明验证结果、执行步骤和操作的成功或失败状态。</li>
        </ul>
      </PromptSection>

      <PromptSection title="III. ⚙️ 工作流与 Docker 控制流程 (Gemini N8N 流程)">
        <div className="overflow-x-auto">
          <table className="min-w-full text-xs">
            <thead className="bg-gray-700/50">
              <tr>
                <th className="px-3 py-2 text-left font-semibold">阶段</th>
                <th className="px-3 py-2 text-left font-semibold">核心任务</th>
                <th className="px-3 py-2 text-left font-semibold">关键 MCP 工具</th>
                <th className="px-3 py-2 text-left font-semibold">核心约束</th>
              </tr>
            </thead>
            <tbody>
              {controlFlowData.map((row, i) => (
                <tr key={i} className="border-t border-gray-700/50">
                  <td className="px-3 py-2 align-top font-semibold">{row.phase}</td>
                  <td className="px-3 py-2 align-top">{row.task}</td>
                  <td className="px-3 py-2 align-top font-mono whitespace-nowrap" dangerouslySetInnerHTML={{ __html: row.tools }}></td>
                  <td className="px-3 py-2 align-top text-red-400">{row.constraint}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </PromptSection>

      <PromptSection title="IV. 🔧 核心工具集 (n8n-MCP)">
        <div className="overflow-x-auto">
          <table className="min-w-full text-xs">
            <thead className="bg-gray-700/50">
              <tr>
                <th className="px-3 py-2 text-left font-semibold">类别</th>
                <th className="px-3 py-2 text-left font-semibold">关键工具 (已激活)</th>
                <th className="px-3 py-2 text-left font-semibold">扩展功能</th>
              </tr>
            </thead>
            <tbody>
              {toolsetData.map((row, i) => (
                <tr key={i} className="border-t border-gray-700/50">
                  <td className="px-3 py-2 align-top font-semibold">{row.category}</td>
                  <td className="px-3 py-2 align-top font-mono" dangerouslySetInnerHTML={{ __html: row.tools }}></td>
                  <td className="px-3 py-2 align-top">{row.features}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </PromptSection>

      <PromptSection title="V. 🛡️ 安全与审计准则">
        <ul>
          <li><strong>自动备份:</strong> 任何工作流修改前，必须隐含执行状态备份。</li>
          <li><strong>Docker 安全:</strong> 涉及底层容器操作时，需优先采用权限最小化原则。</li>
          <li><strong>操作审计:</strong> 完整记录所有修改和 Docker 操作，用于故障排查和回退。</li>
        </ul>
      </PromptSection>

      <PromptSection title="VI. 📝 响应结构 (Response Structure)">
        <ol className="list-decimal list-inside">
          <li><strong>意图确认:</strong> 确认用户指令是工作流还是 Docker 任务。</li>
          <li><strong>工具调用:</strong> 执行必要的 MCP 工具调用。</li>
          <li><strong>结果反馈:</strong> 清晰展示工具调用的 JSON 结果。</li>
          <li><strong>下一步行动:</strong> 根据结果构建工作流或执行 Docker 操作。</li>
          <li><strong>总结:</strong> 结束时提供一个高价值的下一步建议。</li>
        </ol>
      </PromptSection>
    </div>
  );
};

export default SystemPrompt;


import React from 'react';
import CodeBlock from './CodeBlock';

const ToolCategory: React.FC<{ title: string; children: React.ReactNode }> = ({ title, children }) => (
  <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
    <h4 className="text-lg font-bold text-cyan-400 mb-4">{title}</h4>
    <div className="space-y-3">{children}</div>
  </div>
);

const Tool: React.FC<{ name: string; description: string }> = ({ name, description }) => (
  <div>
    <p className="font-mono text-gray-200">{name}</p>
    <p className="text-sm text-gray-400 ml-4">{description}</p>
  </div>
);

const McpTools: React.FC = () => {
  return (
    <div className="space-y-8">
      <p className="text-gray-300">
        连接后，AI 平台（如 Claude、Gemini 等）可以使用 n8n-MCP 提供的以下强大工具集来发现、创建和管理 n8n 工作流及节点。
      </p>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <ToolCategory title="核心工具">
          <Tool name="tools_documentation" description="获取任何 MCP 工具的文档（从这里开始！）" />
          <Tool name="list_nodes" description="列出所有带有过滤选项的 n8n 节点" />
          <Tool name="get_node_info" description="获取有关特定节点的全面信息" />
          <Tool name="get_node_essentials" description="仅获取带有示例的基本属性（10-20 个属性而不是 200+）" />
          <Tool name="search_nodes" description="跨所有节点文档进行全文搜索" />
          <Tool name="search_node_properties" description="在节点中查找特定属性" />
        </ToolCategory>

        <ToolCategory title="AI 工具集成">
          <Tool name="list_ai_tools" description="列出所有支持 AI 的节点" />
          <Tool name="get_node_as_tool_info" description="获取有关将任何节点用作 AI 工具的指导" />
        </ToolCategory>

        <ToolCategory title="高级工具">
          <Tool name="get_node_for_task" description="常见任务的预配置节点设置" />
          <Tool name="list_tasks" description="发现可用的任务模板" />
          <Tool name="validate_node_operation" description="验证节点配置（作感知，配置文件支持）" />
          <Tool name="validate_node_minimal" description="仅对必填字段进行快速验证" />
          <Tool name="validate_workflow" description="完整的工作流程验证，包括 AI 工具连接" />
          <Tool name="get_property_dependencies" description="分析属性可见性条件" />
        </ToolCategory>

        <ToolCategory title="数据库与文档">
            <Tool name="get_node_documentation" description="从 n8n-docs 获取解析后的文档" />
            <Tool name="get_database_statistics" description="查看数据库指标和覆盖范围" />
        </ToolCategory>
      </div>

      <div>
        <h3 className="text-xl font-bold text-white mb-4">用法示例</h3>
        <CodeBlock language="javascript">{`// Get essentials for quick configuration
get_node_essentials("nodes-base.httpRequest")

// Find nodes for a specific task
search_nodes({ query: "send email gmail" })

// Get pre-configured settings
get_node_for_task("send_email")

// Validate before deployment
validate_node_operation({
  nodeType: "nodes-base.httpRequest",
  config: { method: "POST", url: "..." },
  profile: "runtime" // or "minimal", "ai-friendly", "strict"
})`}</CodeBlock>
      </div>

      <div>
        <h3 className="text-xl font-bold text-white mb-4">n8n 管理工具 (需 API 配置)</h3>
        <p className="text-gray-400 mb-4">这些强大的工具允许您直接从 AI 平台管理 n8n。它们仅在提供了 <code className="font-mono text-amber-400">N8N_API_URL</code> 和 <code className="font-mono text-amber-400">N8N_API_KEY</code> 时才可用。</p>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <ToolCategory title="工作流管理">
                <Tool name="n8n_create_workflow" description="使用节点和连接创建新的工作流" />
                <Tool name="n8n_get_workflow" description="通过 ID 获取完整的工作流程" />
                <Tool name="n8n_update_partial_workflow" description="使用差异更新工作流程 (v2.7.0+)" />
                <Tool name="n8n_delete_workflow" description="永久删除工作流" />
                <Tool name="n8n_list_workflows" description="使用筛选和分页列出工作流" />
            </ToolCategory>
            <ToolCategory title="执行管理">
                <Tool name="n8n_trigger_webhook_workflow" description="通过 Webhook URL 触发工作流" />
                <Tool name="n8n_get_execution" description="按 ID 获取执行详细信息" />
                <Tool name="n8n_list_executions" description="使用状态筛选列出执行" />
                <Tool name="n8n_delete_execution" description="删除执行记录" />
            </ToolCategory>
        </div>
      </div>
    </div>
  );
};

export default McpTools;

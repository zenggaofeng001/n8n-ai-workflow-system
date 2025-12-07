
import React from 'react';
import CodeBlock from './CodeBlock';
import { CpuChipIcon } from './Icons';

const WorkflowGeneration: React.FC = () => {
  return (
    <div className="space-y-12">
      <div>
        <h4 className="text-lg font-bold text-white mb-3">AI 工作流程构建器</h4>
        <p className="text-gray-300">
          AI工作流程构建器将你的自然语言提示转化为可用的自动化。描述你想构建的内容，n8n会生成一个草稿工作流程，通过添加和配置节点并布线逻辑。之后，你可以直接在编辑器中优化、扩展或调整工作流程。此功能帮助您更快地从想法到实施，同时不失去技术控制权。
        </p>
      </div>

      <div>
        <h4 className="text-lg font-bold text-white mb-3">整合灵活性：连接万物</h4>
        <p className="text-gray-300">
          整合你常用的应用，建立自定义连接，连接大量数据源、工具、大型语言模型、向量存储器、MCP服务器，甚至其他代理。通过 HTTP 请求节点访问任何 REST API。想从外部AI系统调用n8n工作流程？使用 <code className="font-mono text-amber-400">MCP Server Trigger</code> 节点即可实现最大灵活性。
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-8">
        <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
          <h4 className="text-xl font-bold text-white mb-4">方法 1: 使用现成工作流模板</h4>
          <p className="text-sm text-gray-400 mb-4">利用 n8n 官方包含 2000+ 高质量模板的庞大模板库。</p>
          <ol className="list-decimal list-inside space-y-3 text-sm text-gray-300">
            <li>
              <strong>获取模板库:</strong> 访问 <a href="https://n8n.io/workflows/" target="_blank" rel="noopener noreferrer" className="text-teal-400 hover:underline">n8n 工作流模板库</a> 并下载所需的 JSON 文件。
            </li>
            <li>
              <strong>导入到 n8n:</strong> 在 n8n 编辑器中，点击菜单 (☰) → 导入工作流，并上传下载的 JSON 文件。
            </li>
            <li>
              <strong>配置和运行:</strong> 根据需要更新凭据或 Webhook URL，然后保存并运行工作流以验证其功能。
            </li>
          </ol>
        </div>
        <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
          <h4 className="text-xl font-bold text-white mb-4">方法 2: 使用 Python 脚本批量管理</h4>
          <p className="text-sm text-gray-400 mb-4">通过本地脚本环境，对模板库进行高级搜索和管理。</p>
          <ol className="list-decimal list-inside space-y-3 text-sm text-gray-300">
            <li>
              <strong>安装依赖:</strong> 克隆模板库并安装依赖。
              <CodeBlock language="bash">{`git clone https://github.com/n8n-io/n8n-workflows.git
cd n8n-workflows
pip install -r requirements.txt`}</CodeBlock>
            </li>
            <li>
              <strong>启动本地搜索服务:</strong> 启动 FastAPI 服务以快速查找工作流。
            </li>
          </ol>
        </div>
      </div>

      <div className="border-t border-cyan-500/30 pt-8">
        <div className="bg-gray-800 border border-cyan-500/50 rounded-xl p-6 shadow-lg shadow-cyan-500/10">
            <div className="flex items-center mb-4">
                <CpuChipIcon className="h-10 w-10 text-cyan-400 mr-4" />
                <div>
                    <h3 className="text-2xl font-bold text-white">AI 协调与增强</h3>
                    <p className="text-cyan-300">作为 Gemini 智能体，我的职责是协调以上所有流程</p>
                </div>
            </div>
            <p className="text-gray-300">
              我将无缝接入并调用 <code>n8n-workflows</code> 库，为您提供强大的模板管理能力。我可以根据您的自然语言需求：
            </p>
            <ul className="mt-4 space-y-2 list-disc list-inside text-gray-300">
                <li><strong>智能搜索:</strong> 在 2000+ 模板中为您找到最相关的解决方案。</li>
                <li><strong>分析与拆分:</strong> 分析复杂工作流的 JSON 结构，将其拆解为可复用的功能模块（例如，一个“文章发布”模块）。</li>
                <li><strong>自动导入:</strong> 将选定或生成的工作流模板直接下载并导入到您的 n8n 实例中，供您立即使用和修改。</li>
            </ul>
        </div>
      </div>
    </div>
  );
};

export default WorkflowGeneration;

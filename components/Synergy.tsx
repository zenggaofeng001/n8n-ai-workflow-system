
import React from 'react';
import { CpuChipIcon, BookOpenIcon } from './Icons';

const Synergy: React.FC = () => {
  return (
    <div className="space-y-10">
      <div className="relative">
        <div className="grid md:grid-cols-2 gap-8 items-stretch">
          {/* n8n-mcp Card */}
          <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6 h-full flex flex-col">
            <div className="flex items-center mb-4">
              <CpuChipIcon className="h-8 w-8 text-cyan-400 mr-3" />
              <h3 className="text-xl font-bold text-white">n8n-mcp</h3>
            </div>
            <p className="text-sm text-gray-400 mb-4 flex-grow">智能控制核心，负责执行操作和决策。</p>
            <ul className="space-y-2 text-sm text-gray-300">
              <li className="flex items-start"><span className="text-cyan-400 mr-2 mt-1">&#10148;</span> 控制 n8n 工作流</li>
              <li className="flex items-start"><span className="text-cyan-400 mr-2 mt-1">&#10148;</span> 管理 Docker 容器</li>
              <li className="flex items-start"><span className="text-cyan-400 mr-2 mt-1">&#10148;</span> 解析自然语言指令</li>
            </ul>
          </div>

          {/* n8n-workflow Card */}
          <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6 h-full flex flex-col">
            <div className="flex items-center mb-4">
              <BookOpenIcon className="h-8 w-8 text-teal-400 mr-3" />
              <h3 className="text-xl font-bold text-white">n8n-workflow</h3>
            </div>
            <p className="text-sm text-gray-400 mb-4 flex-grow">包含 2000+ 案例的工作流知识库。</p>
            <ul className="space-y-2 text-sm text-gray-300">
              <li className="flex items-start"><span className="text-teal-400 mr-2 mt-1">&#10148;</span> 提供最佳实践案例</li>
              <li className="flex items-start"><span className="text-teal-400 mr-2 mt-1">&#10148;</span> 可拆分为功能模块</li>
              <li className="flex items-start"><span className="text-teal-400 mr-2 mt-1">&#10148;</span> 作为 AI 学习和借鉴的源泉</li>
            </ul>
          </div>
        </div>
        <div className="absolute inset-0 flex items-center justify-center" aria-hidden="true">
            <div className="h-10 w-10 bg-gray-900 border-2 border-gray-600 rounded-full flex items-center justify-center text-2xl text-gray-400 font-bold">+</div>
        </div>
      </div>

      {/* Synergy Result */}
      <div className="text-center border-t border-gray-700/50 pt-8">
        <h4 className="text-lg font-semibold text-white">协同成果：功能模块化</h4>
        <p className="text-gray-400 mt-2 max-w-2xl mx-auto text-sm">
          <code>n8n-mcp</code> 通过学习 <code>n8n-workflow</code> 的海量案例，能够将复杂的工作流拆解为可复用的功能模块。例如，一个“文章写作”功能可以被识别为由多个节点组合的模块，并能被 AI 独立调用和组装。
        </p>
      </div>

      {/* Semantic Versioning */}
      <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
        <h4 className="text-lg font-bold text-white mb-3">参考学习：语义版本管理 (Semantic Versioning)</h4>
        <p className="text-sm text-gray-400">
          项目采用 <code className="text-amber-400 bg-amber-900/30 px-1.5 py-0.5 rounded">2.0.0</code> 这样的语义化版本控制。这是一种行业标准，通过版本号（主版本号.次版本号.修订号）清晰地传达了更新的性质。<code>n8n-mcp</code> 在进行工作流或服务更新时，也应参考此规范，确保版本迭代的清晰性和可追溯性，这对于维护复杂自动化系统至关重要。
        </p>
      </div>
    </div>
  );
};

export default Synergy;

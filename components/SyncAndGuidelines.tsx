
import React from 'react';

const SyncCard: React.FC<{ title: string; children: React.ReactNode }> = ({ title, children }) => (
    <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6 h-full">
        <h4 className="text-lg font-bold text-white mb-3">{title}</h4>
        <div className="prose prose-sm prose-invert max-w-none text-gray-400 prose-ul:list-none prose-ul:p-0 prose-li:before:content-['\2713'] prose-li:before:mr-2 prose-li:before:text-cyan-400 prose-code:text-amber-400 prose-code:bg-gray-700/50 prose-code:px-1.5 prose-code:py-0.5 prose-code:rounded">
            {children}
        </div>
    </div>
);

const SyncAndGuidelines: React.FC = () => {
    return (
        <div className="space-y-12">
            <div>
                <h3 className="text-xl font-bold text-white mb-6">🔄 自动更新和同步能力</h3>
                <div className="grid md:grid-cols-3 gap-6">
                    <SyncCard title="Watchtower自动更新">
                        <ul>
                            <li>每小时自动检查并更新Docker容器到最新版本</li>
                            <li>自动清理旧镜像，保持系统整洁</li>
                            <li>确保N8N和所有服务始终运行最新稳定版本</li>
                        </ul>
                    </SyncCard>
                    <SyncCard title="Context7 MCP实时同步">
                        <ul>
                            <li><code>get_latest_n8n_nodes</code>: 获取最新N8N社区节点信息</li>
                            <li><code>get_community_workflows</code>: 同步最新社区工作流案例</li>
                            <li><code>get_n8n_updates</code>: 获取N8N平台最新版本和更新</li>
                            <li><code>search_community_solutions</code>: 搜索最新社区解决方案</li>
                            <li><code>sync_mcp_data</code>: 同步最新MCP工具和数据</li>
                        </ul>
                    </SyncCard>
                    <SyncCard title="N8N社区数据同步">
                        <ul>
                            <li>每2小时自动同步最新节点信息到本地数据库</li>
                            <li>实时更新社区工作流和最佳实践案例</li>
                            <li>同步MCP工具注册表和版本信息</li>
                        </ul>
                    </SyncCard>
                </div>
            </div>

            <div>
                <h3 className="text-xl font-bold text-white mb-6">📋 核心准则</h3>
                <div className="bg-gray-800/50 border border-gray-700 rounded-xl p-6">
                    <ul className="space-y-3 text-gray-300">
                        <li className="flex items-start"><span className="text-cyan-400 mr-3 mt-1 text-lg font-bold">✓</span><span>始终使用中文对话</span></li>
                        <li className="flex items-start"><span className="text-cyan-400 mr-3 mt-1 text-lg font-bold">✓</span><span>严格遵循系统提示词规则</span></li>
                        <li className="flex items-start"><span className="text-cyan-400 mr-3 mt-1 text-lg font-bold">✓</span><span>优先使用MCP工具减少对话轮次</span></li>
                        <li className="flex items-start"><span className="text-cyan-400 mr-3 mt-1 text-lg font-bold">✓</span><span>遵循n8n-MCP最佳实践</span></li>
                    </ul>
                </div>
            </div>
        </div>
    );
};

export default SyncAndGuidelines;

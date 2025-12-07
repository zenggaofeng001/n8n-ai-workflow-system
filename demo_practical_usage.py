"""
实战演示：如何使用 n8n 超级大脑系统
"""

import json

class PracticalDemo:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
    
    def demo_1_find_node(self):
        """演示 1: 查找节点"""
        print("\n" + "="*60)
        print("📍 演示 1: 查找特定功能的节点")
        print("="*60)
        
        print("\n需求: 我想使用 AI 生成图片")
        
        # 加载节点数据
        with open(f'{self.base_dir}/official_nodes/nodes_complete.json', 'r', encoding='utf-8') as f:
            nodes = json.load(f)
        
        # 搜索相关节点
        ai_image_nodes = []
        for node_name, node_info in nodes['nodes'].items():
            if 'openai' in node_name.lower() or 'image' in node_info.get('description', '').lower():
                ai_image_nodes.append({
                    'name': node_info.get('displayName', node_name),
                    'description': node_info.get('description', ''),
                    'type': node_name
                })
        
        print(f"\n找到 {len(ai_image_nodes)} 个相关节点:")
        for node in ai_image_nodes[:3]:
            print(f"\n✓ {node['name']}")
            print(f"  描述: {node['description']}")
            print(f"  类型: {node['type']}")
    
    def demo_2_use_module(self):
        """演示 2: 使用功能模块"""
        print("\n" + "="*60)
        print("🧩 演示 2: 使用预定义功能模块")
        print("="*60)
        
        print("\n需求: 快速搭建一个文生图服务")
        
        # 加载模块库
        with open(f'{self.base_dir}/functional_modules/complete_library.json', 'r', encoding='utf-8') as f:
            library = json.load(f)
        
        # 获取文生图模块
        module = library['modules']['text_to_image']
        
        print(f"\n✓ 找到模块: {module['name']}")
        print(f"  描述: {module['description']}")
        print(f"\n  需要的节点:")
        for node in module['nodes']:
            print(f"    - {node['name']} ({node['type']})")
        
        print(f"\n  输入参数:")
        for key, value in module['inputs'].items():
            print(f"    - {key}: {value}")
        
        print(f"\n  输出结果:")
        for key, value in module['outputs'].items():
            print(f"    - {key}: {value}")
        
        print(f"\n  适用场景:")
        for use_case in module['use_cases']:
            print(f"    - {use_case}")
    
    def demo_3_use_combination(self):
        """演示 3: 使用组合方案"""
        print("\n" + "="*60)
        print("🔗 演示 3: 使用预定义组合方案")
        print("="*60)
        
        print("\n需求: 搭建一个智能新闻系统")
        
        # 加载组合方案
        with open(f'{self.base_dir}/functional_modules/complete_combinations.json', 'r', encoding='utf-8') as f:
            combinations = json.load(f)
        
        # 获取智能新闻系统
        combo = next(c for c in combinations['combinations'] if c['id'] == 'smart_news_system')
        
        print(f"\n✓ 找到方案: {combo['name']}")
        print(f"  工作流: {combo['workflow']}")
        print(f"  说明: {combo['description']}")
        print(f"  适用: {combo['use_case']}")
        
        print(f"\n  包含的模块:")
        for module_id in combo['modules']:
            print(f"    - {module_id}")
        
        print(f"\n  实施步骤:")
        print(f"    1. 配置 RSS 源")
        print(f"    2. 设置 AI 翻译参数")
        print(f"    3. 连接 Notion 数据库")
        print(f"    4. 配置飞书 Webhook")
        print(f"    5. 测试并启动")
    
    def demo_4_prompt_engineering(self):
        """演示 4: 提示词工程"""
        print("\n" + "="*60)
        print("📝 演示 4: 使用提示词模板")
        print("="*60)
        
        print("\n需求: 让 AI 总结文章")
        
        # 加载提示词指南
        with open(f'{self.base_dir}/ai_core/prompt_engineering_guide.json', 'r', encoding='utf-8') as f:
            guide = json.load(f)
        
        # 获取总结模板
        templates = guide['sections']['templates']['templates']
        summary_template = next(t for t in templates if t['scenario'] == '内容总结')
        
        print(f"\n✓ 找到模板: {summary_template['scenario']}")
        print(f"\n提示词:")
        print("-" * 60)
        print(summary_template['prompt'])
        print("-" * 60)
        
        print(f"\n使用方法:")
        print(f"  1. 将模板复制到 AI 节点")
        print(f"  2. 替换 {{{{ $json.content }}}} 为实际数据")
        print(f"  3. 根据需要调整要求")
    
    def demo_5_mcp_tool(self):
        """演示 5: MCP 工具使用"""
        print("\n" + "="*60)
        print("🔌 演示 5: 创建 MCP 工具")
        print("="*60)
        
        print("\n需求: 让 AI 能够查询数据库")
        
        # 加载 MCP 知识库
        with open(f'{self.base_dir}/ai_core/mcp_knowledge_base.json', 'r', encoding='utf-8') as f:
            mcp = json.load(f)
        
        # 获取数据库工具示例
        tool_types = mcp['sections']['tool_types']['types']
        db_tool = next(t for t in tool_types if t['name'] == 'Database Tool')
        
        print(f"\n✓ 工具类型: {db_tool['name']}")
        print(f"  描述: {db_tool['description']}")
        
        print(f"\n  示例定义:")
        example = db_tool['example']
        print(f"    工具名: {example['tool_name']}")
        print(f"    说明: {example['description']}")
        print(f"    参数: {example['parameters']}")
        
        print(f"\n  使用示例:")
        print(f"    {example['usage']}")
    
    def demo_6_node_recommendation(self):
        """演示 6: 节点推荐"""
        print("\n" + "="*60)
        print("💡 演示 6: 获取节点推荐")
        print("="*60)
        
        print("\n场景: 我使用了 HTTP Request 节点，接下来应该用什么？")
        
        # 加载节点推荐
        with open(f'{self.base_dir}/node_relationships/recommendations.json', 'r', encoding='utf-8') as f:
            recommendations = json.load(f)
        
        # 获取 HTTP Request 的推荐
        http_rec = recommendations['recommendations'].get('httpRequest', {})
        
        if http_rec.get('often_followed_by'):
            print(f"\n✓ 常用的后续节点:")
            for rec in http_rec['often_followed_by'][:5]:
                print(f"    - {rec['node']} (使用次数: {rec['count']})")
        
        if http_rec.get('often_preceded_by'):
            print(f"\n✓ 常用的前置节点:")
            for rec in http_rec['often_preceded_by'][:5]:
                print(f"    - {rec['node']} (使用次数: {rec['count']})")
    
    def demo_7_workflow_pattern(self):
        """演示 7: 工作流模式"""
        print("\n" + "="*60)
        print("📋 演示 7: 使用工作流模式")
        print("="*60)
        
        print("\n需求: 了解 RAG 问答的工作流模式")
        
        # 加载知识图谱
        with open(f'{self.base_dir}/knowledge_graph/complete_graph.json', 'r', encoding='utf-8') as f:
            graph = json.load(f)
        
        # 获取 RAG 模式
        patterns = graph['workflow_patterns']
        rag_pattern = next(p for p in patterns if p['id'] == 'rag_pattern')
        
        print(f"\n✓ 模式: {rag_pattern.get('name', 'RAG Pattern')}")
        print(f"  描述: {rag_pattern.get('description', 'RAG 检索增强生成')}")
        if 'pattern' in rag_pattern:
            print(f"  节点序列: {' → '.join(rag_pattern['pattern'])}")
        
        print(f"\n  示例:")
        for example in rag_pattern['examples']:
            print(f"    {' → '.join(example['nodes'])}")
            print(f"    用途: {example['use_case']}")
    
    def run_all_demos(self):
        """运行所有演示"""
        print("="*60)
        print("n8n 超级大脑实战演示")
        print("="*60)
        
        self.demo_1_find_node()
        self.demo_2_use_module()
        self.demo_3_use_combination()
        self.demo_4_prompt_engineering()
        self.demo_5_mcp_tool()
        self.demo_6_node_recommendation()
        self.demo_7_workflow_pattern()
        
        print("\n" + "="*60)
        print("✅ 演示完成！")
        print("="*60)
        print("\n💡 提示:")
        print("  - 所有知识都在 complete_knowledge_base/ 目录")
        print("  - 可以直接在 Python 中加载和使用")
        print("  - 也可以集成到 AI 生成器中")
        print("  - 查看各个 JSON 文件获取完整信息")
        print("\n")


if __name__ == "__main__":
    demo = PracticalDemo()
    demo.run_all_demos()

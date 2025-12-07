"""
n8n 超级大脑完整系统测试
测试所有核心功能
"""

import json
import os
from datetime import datetime

class SystemTester:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        self.test_results = {
            'timestamp': datetime.now().isoformat(),
            'tests': [],
            'passed': 0,
            'failed': 0
        }
    
    def test_knowledge_base(self):
        """测试知识库"""
        print("\n" + "="*60)
        print("📚 测试 1: 知识库完整性")
        print("="*60)
        
        tests = [
            {
                'name': '官方节点数据',
                'file': f'{self.base_dir}/official_nodes/nodes_complete.json',
                'check': lambda data: len(data.get('nodes', {})) > 500
            },
            {
                'name': '社区节点数据',
                'file': f'{self.base_dir}/community_nodes/all_community_nodes.json',
                'check': lambda data: len(data.get('nodes', [])) > 1000
            },
            {
                'name': '功能模块库',
                'file': f'{self.base_dir}/functional_modules/complete_library.json',
                'check': lambda data: len(data.get('modules', {})) >= 20
            },
            {
                'name': '知识图谱',
                'file': f'{self.base_dir}/knowledge_graph/complete_graph.json',
                'check': lambda data: 'workflow_patterns' in data
            },
            {
                'name': 'AI 提示词指南',
                'file': f'{self.base_dir}/ai_core/prompt_engineering_guide.json',
                'check': lambda data: 'sections' in data
            },
            {
                'name': 'MCP 知识库',
                'file': f'{self.base_dir}/ai_core/mcp_knowledge_base.json',
                'check': lambda data: 'sections' in data
            }
        ]
        
        for test in tests:
            result = self.run_test(test['name'], test['file'], test['check'])
            self.test_results['tests'].append(result)
            if result['passed']:
                self.test_results['passed'] += 1
            else:
                self.test_results['failed'] += 1
    
    def test_functional_modules(self):
        """测试功能模块"""
        print("\n" + "="*60)
        print("🧩 测试 2: 功能模块系统")
        print("="*60)
        
        try:
            with open(f'{self.base_dir}/functional_modules/complete_library.json', 'r', encoding='utf-8') as f:
                library = json.load(f)
            
            # 测试模块分类
            categories = library.get('categories', {})
            print(f"\n✓ 模块分类: {len(categories)} 个")
            for cat_id, cat_info in categories.items():
                print(f"  - {cat_info['name']}: {len(cat_info['modules'])} 个模块")
            
            # 测试模块完整性
            modules = library.get('modules', {})
            print(f"\n✓ 模块总数: {len(modules)} 个")
            
            # 检查每个模块的必要字段
            incomplete_modules = []
            for module_id, module in modules.items():
                required_fields = ['name', 'description', 'nodes', 'inputs', 'outputs', 'use_cases']
                missing_fields = [f for f in required_fields if f not in module]
                if missing_fields:
                    incomplete_modules.append((module_id, missing_fields))
            
            if incomplete_modules:
                print(f"\n⚠️  {len(incomplete_modules)} 个模块缺少字段:")
                for module_id, fields in incomplete_modules[:3]:
                    print(f"  - {module_id}: 缺少 {', '.join(fields)}")
            else:
                print(f"\n✓ 所有模块字段完整")
            
            self.test_results['tests'].append({
                'name': '功能模块系统',
                'passed': len(incomplete_modules) == 0,
                'details': f'{len(modules)} 个模块, {len(categories)} 个分类'
            })
            
            if len(incomplete_modules) == 0:
                self.test_results['passed'] += 1
            else:
                self.test_results['failed'] += 1
        
        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            self.test_results['tests'].append({
                'name': '功能模块系统',
                'passed': False,
                'error': str(e)
            })
            self.test_results['failed'] += 1
    
    def test_ai_knowledge(self):
        """测试 AI 核心知识"""
        print("\n" + "="*60)
        print("🧠 测试 3: AI 核心知识")
        print("="*60)
        
        try:
            # 测试提示词指南
            with open(f'{self.base_dir}/ai_core/prompt_engineering_guide.json', 'r', encoding='utf-8') as f:
                prompt_guide = json.load(f)
            
            sections = prompt_guide.get('sections', {})
            print(f"\n✓ 提示词指南章节: {len(sections)} 个")
            
            # 统计内容
            principles = len(sections.get('basic_principles', {}).get('principles', []))
            techniques = len(sections.get('n8n_specific', {}).get('techniques', []))
            advanced = len(sections.get('advanced_techniques', {}).get('techniques', []))
            templates = len(sections.get('templates', {}).get('templates', []))
            
            print(f"  - 基础原则: {principles} 个")
            print(f"  - n8n 技巧: {techniques} 个")
            print(f"  - 高级技巧: {advanced} 个")
            print(f"  - 场景模板: {templates} 个")
            
            # 测试 MCP 知识库
            with open(f'{self.base_dir}/ai_core/mcp_knowledge_base.json', 'r', encoding='utf-8') as f:
                mcp_knowledge = json.load(f)
            
            mcp_sections = mcp_knowledge.get('sections', {})
            print(f"\n✓ MCP 知识库章节: {len(mcp_sections)} 个")
            
            tool_types = len(mcp_sections.get('tool_types', {}).get('types', []))
            practices = len(mcp_sections.get('best_practices', {}).get('practices', []))
            cases = len(mcp_sections.get('case_studies', {}).get('cases', []))
            
            print(f"  - 工具类型: {tool_types} 个")
            print(f"  - 最佳实践: {practices} 条")
            print(f"  - 实战案例: {cases} 个")
            
            # 测试实战示例
            with open(f'{self.base_dir}/ai_core/practical_examples.json', 'r', encoding='utf-8') as f:
                examples = json.load(f)
            
            total_examples = sum(len(cat['examples']) for cat in examples.get('categories', {}).values())
            print(f"\n✓ 实战示例: {total_examples} 个")
            
            self.test_results['tests'].append({
                'name': 'AI 核心知识',
                'passed': True,
                'details': f'提示词 {principles+techniques+advanced+templates} 项, MCP {tool_types+practices+cases} 项, 示例 {total_examples} 个'
            })
            self.test_results['passed'] += 1
        
        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            self.test_results['tests'].append({
                'name': 'AI 核心知识',
                'passed': False,
                'error': str(e)
            })
            self.test_results['failed'] += 1
    
    def test_workflow_generation(self):
        """测试工作流生成"""
        print("\n" + "="*60)
        print("⚙️  测试 4: 工作流生成能力")
        print("="*60)
        
        try:
            # 加载知识库
            with open(f'{self.base_dir}/official_nodes/nodes_complete.json', 'r', encoding='utf-8') as f:
                nodes_data = json.load(f)
            
            with open(f'{self.base_dir}/functional_modules/complete_library.json', 'r', encoding='utf-8') as f:
                modules_data = json.load(f)
            
            print(f"\n✓ 可用节点: {nodes_data.get('total_nodes', 0)} 个")
            print(f"✓ 可用模块: {len(modules_data.get('modules', {}))} 个")
            
            # 测试模块组合
            with open(f'{self.base_dir}/functional_modules/complete_combinations.json', 'r', encoding='utf-8') as f:
                combinations = json.load(f)
            
            print(f"✓ 预定义组合: {len(combinations.get('combinations', []))} 个")
            
            # 显示组合示例
            print(f"\n组合方案示例:")
            for combo in combinations.get('combinations', [])[:3]:
                print(f"  - {combo['name']}: {combo['workflow']}")
            
            self.test_results['tests'].append({
                'name': '工作流生成能力',
                'passed': True,
                'details': f"{nodes_data.get('total_nodes', 0)} 节点, {len(modules_data.get('modules', {}))} 模块, {len(combinations.get('combinations', []))} 组合"
            })
            self.test_results['passed'] += 1
        
        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            self.test_results['tests'].append({
                'name': '工作流生成能力',
                'passed': False,
                'error': str(e)
            })
            self.test_results['failed'] += 1
    
    def test_node_relationships(self):
        """测试节点关系"""
        print("\n" + "="*60)
        print("🔗 测试 5: 节点关系分析")
        print("="*60)
        
        try:
            # 测试节点分类
            with open(f'{self.base_dir}/node_relationships/categories.json', 'r', encoding='utf-8') as f:
                categories = json.load(f)
            
            cats = categories.get('categories', {})
            print(f"\n✓ 节点分类: {len(cats)} 个")
            for cat_name, nodes in cats.items():
                print(f"  - {cat_name}: {len(nodes)} 个节点")
            
            # 测试兼容性规则
            with open(f'{self.base_dir}/node_relationships/compatibility_rules.json', 'r', encoding='utf-8') as f:
                rules = json.load(f)
            
            print(f"\n✓ 兼容性规则: {len(rules.get('rules', {}))} 条")
            
            # 测试节点推荐
            with open(f'{self.base_dir}/node_relationships/recommendations.json', 'r', encoding='utf-8') as f:
                recommendations = json.load(f)
            
            print(f"✓ 节点推荐: {recommendations.get('total_nodes', 0)} 个节点")
            
            self.test_results['tests'].append({
                'name': '节点关系分析',
                'passed': True,
                'details': f"{len(cats)} 分类, {len(rules.get('rules', {}))} 规则"
            })
            self.test_results['passed'] += 1
        
        except Exception as e:
            print(f"\n❌ 测试失败: {e}")
            self.test_results['tests'].append({
                'name': '节点关系分析',
                'passed': False,
                'error': str(e)
            })
            self.test_results['failed'] += 1
    
    def run_test(self, name, file_path, check_func):
        """运行单个测试"""
        try:
            if not os.path.exists(file_path):
                print(f"❌ {name}: 文件不存在")
                return {'name': name, 'passed': False, 'error': '文件不存在'}
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if check_func(data):
                print(f"✓ {name}: 通过")
                return {'name': name, 'passed': True}
            else:
                print(f"❌ {name}: 检查失败")
                return {'name': name, 'passed': False, 'error': '检查失败'}
        
        except Exception as e:
            print(f"❌ {name}: {str(e)}")
            return {'name': name, 'passed': False, 'error': str(e)}
    
    def generate_report(self):
        """生成测试报告"""
        print("\n" + "="*60)
        print("📊 测试报告")
        print("="*60)
        
        total = self.test_results['passed'] + self.test_results['failed']
        pass_rate = (self.test_results['passed'] / total * 100) if total > 0 else 0
        
        print(f"\n总测试数: {total}")
        print(f"通过: {self.test_results['passed']} ✓")
        print(f"失败: {self.test_results['failed']} ✗")
        print(f"通过率: {pass_rate:.1f}%")
        
        print(f"\n详细结果:")
        for test in self.test_results['tests']:
            status = "✓" if test['passed'] else "✗"
            print(f"  {status} {test['name']}")
            if 'details' in test:
                print(f"    {test['details']}")
            if 'error' in test:
                print(f"    错误: {test['error']}")
        
        # 保存报告
        report_file = 'test_report.json'
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(self.test_results, f, indent=2, ensure_ascii=False)
        
        print(f"\n报告已保存: {report_file}")
        
        return pass_rate >= 80
    
    def run_all_tests(self):
        """运行所有测试"""
        print("="*60)
        print("🚀 n8n 超级大脑系统测试")
        print("="*60)
        print(f"\n开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 运行测试
        self.test_knowledge_base()
        self.test_functional_modules()
        self.test_ai_knowledge()
        self.test_workflow_generation()
        self.test_node_relationships()
        
        # 生成报告
        success = self.generate_report()
        
        print("\n" + "="*60)
        if success:
            print("✅ 测试通过！系统运行正常")
        else:
            print("⚠️  部分测试失败，请检查错误信息")
        print("="*60 + "\n")
        
        return success


if __name__ == "__main__":
    tester = SystemTester()
    tester.run_all_tests()

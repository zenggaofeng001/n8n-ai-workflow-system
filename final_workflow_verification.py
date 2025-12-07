#!/usr/bin/env python3
"""
最终工作流验证
验证所有修复后的工作流是否可以正常运行
"""

import json
from pathlib import Path
from typing import Dict, List

class FinalVerification:
    """最终验证器"""
    
    def __init__(self):
        self.available_nodes = self.load_available_nodes()
        print("=" * 60)
        print("✅ 最终工作流验证")
        print("=" * 60)
    
    def load_available_nodes(self) -> set:
        """加载可用节点"""
        nodes = set()
        
        node_files = [
            'n8n-all-nodes.json',
            'n8n-langchain-nodes.json'
        ]
        
        for node_file in node_files:
            if Path(node_file).exists():
                try:
                    with open(node_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    if isinstance(data, list):
                        for node in data:
                            node_name = node.get('name', '')
                            if node_name:
                                nodes.add(node_name)
                
                except Exception as e:
                    print(f"⚠️  加载 {node_file} 失败: {e}")
        
        return nodes
    
    def verify_workflow(self, workflow_path: Path) -> Dict:
        """验证单个工作流"""
        try:
            with open(workflow_path, 'r', encoding='utf-8') as f:
                workflow = json.load(f)
            
            workflow_name = workflow.get('name', workflow_path.stem)
            nodes = workflow.get('nodes', [])
            connections = workflow.get('connections', {})
            
            result = {
                'name': workflow_name,
                'file': str(workflow_path),
                'total_nodes': len(nodes),
                'valid_nodes': 0,
                'invalid_nodes': [],
                'has_trigger': False,
                'all_connected': True,
                'issues': [],
                'warnings': [],
                'status': 'pass'
            }
            
            # 检查节点
            for node in nodes:
                node_type = node.get('type', '')
                node_name = node.get('name', '')
                
                # 检查节点是否存在
                if node_type in self.available_nodes:
                    result['valid_nodes'] += 1
                else:
                    result['invalid_nodes'].append({
                        'name': node_name,
                        'type': node_type
                    })
                    result['issues'].append(f"节点 '{node_name}' 类型 '{node_type}' 不存在")
                    result['status'] = 'fail'
                
                # 检查是否有触发节点
                if 'trigger' in node_type.lower() or 'webhook' in node_type.lower() or 'chat' in node_type.lower():
                    result['has_trigger'] = True
                
                # 检查必填参数
                parameters = node.get('parameters', {})
                
                # HTTP Request 检查
                if 'httprequest' in node_type.lower():
                    if not parameters.get('url'):
                        result['warnings'].append(f"节点 '{node_name}' 缺少 URL 参数")
                
                # OpenAI 检查
                if 'openai' in node_type.lower():
                    if not parameters.get('model') and not parameters.get('modelName'):
                        result['warnings'].append(f"节点 '{node_name}' 可能需要配置模型")
                
                # Vector Store 检查
                if 'vectorstore' in node_type.lower():
                    if not parameters.get('mode'):
                        result['warnings'].append(f"节点 '{node_name}' 需要设置模式 (insert/retrieve)")
            
            # 检查触发节点
            if not result['has_trigger']:
                result['warnings'].append("工作流没有触发节点，需要手动执行")
            
            # 检查连接
            connected_nodes = set()
            for source, targets in connections.items():
                connected_nodes.add(source)
                if isinstance(targets, dict):
                    for target_list in targets.values():
                        if isinstance(target_list, list):
                            for target_group in target_list:
                                if isinstance(target_group, list):
                                    for target in target_group:
                                        if isinstance(target, dict):
                                            connected_nodes.add(target.get('node', ''))
            
            # 检查孤立节点
            for node in nodes:
                node_name = node.get('name', '')
                if node_name not in connected_nodes and not result['has_trigger']:
                    result['warnings'].append(f"节点 '{node_name}' 可能未连接")
            
            return result
        
        except Exception as e:
            return {
                'name': workflow_path.stem,
                'file': str(workflow_path),
                'status': 'error',
                'issues': [f"验证失败: {str(e)}"]
            }
    
    def run_verification(self):
        """运行完整验证"""
        print("\n开始验证修复后的工作流...")
        print("-" * 60)
        
        # 查找修复后的工作流
        fixed_dir = Path('workflows_fixed')
        
        if not fixed_dir.exists():
            print("❌ 未找到 workflows_fixed 目录")
            return
        
        workflow_files = list(fixed_dir.glob('*.json'))
        
        if not workflow_files:
            print("❌ 未找到修复后的工作流文件")
            return
        
        print(f"找到 {len(workflow_files)} 个工作流文件\n")
        
        # 验证每个工作流
        results = []
        
        for workflow_file in workflow_files:
            print(f"验证: {workflow_file.name}")
            result = self.verify_workflow(workflow_file)
            results.append(result)
            
            # 显示结果
            if result['status'] == 'pass':
                print(f"  ✅ 通过验证")
                print(f"     节点: {result['valid_nodes']}/{result['total_nodes']} 有效")
                print(f"     触发器: {'有' if result['has_trigger'] else '无'}")
                
                if result['warnings']:
                    print(f"     ⚠️  警告 ({len(result['warnings'])} 个):")
                    for warning in result['warnings'][:3]:
                        print(f"        - {warning}")
            
            elif result['status'] == 'fail':
                print(f"  ❌ 验证失败")
                print(f"     节点: {result['valid_nodes']}/{result['total_nodes']} 有效")
                print(f"     问题:")
                for issue in result['issues']:
                    print(f"        - {issue}")
            
            else:
                print(f"  ❌ 错误")
                for issue in result.get('issues', []):
                    print(f"     - {issue}")
            
            print()
        
        # 生成总结报告
        self.generate_summary(results)
        
        # 保存详细报告
        self.save_report(results)
    
    def generate_summary(self, results: List[Dict]):
        """生成总结报告"""
        print("=" * 60)
        print("📊 验证总结")
        print("=" * 60)
        
        total = len(results)
        passed = sum(1 for r in results if r['status'] == 'pass')
        failed = sum(1 for r in results if r['status'] == 'fail')
        errors = sum(1 for r in results if r['status'] == 'error')
        
        total_nodes = sum(r.get('total_nodes', 0) for r in results)
        valid_nodes = sum(r.get('valid_nodes', 0) for r in results)
        total_issues = sum(len(r.get('issues', [])) for r in results)
        total_warnings = sum(len(r.get('warnings', [])) for r in results)
        
        print(f"\n工作流统计:")
        print(f"  总数: {total}")
        print(f"  通过: {passed} ✅")
        print(f"  失败: {failed} ❌")
        print(f"  错误: {errors} ❌")
        
        print(f"\n节点统计:")
        print(f"  总节点: {total_nodes}")
        print(f"  有效节点: {valid_nodes}")
        print(f"  有效率: {valid_nodes/total_nodes*100:.1f}%")
        
        print(f"\n问题统计:")
        print(f"  严重问题: {total_issues}")
        print(f"  警告: {total_warnings}")
        
        # 最终结论
        print("\n" + "=" * 60)
        if passed == total and total_issues == 0:
            print("✅ 所有工作流都已成功修复并通过验证！")
            print("   可以导入到 n8n 中使用")
        elif passed == total:
            print("✅ 所有工作流都已通过验证")
            print(f"   但有 {total_warnings} 个警告需要注意")
        elif failed > 0:
            print(f"⚠️  {failed} 个工作流验证失败")
            print("   请检查详细报告并手动修复")
        else:
            print("❌ 验证过程中出现错误")
        
        print("=" * 60)
    
    def save_report(self, results: List[Dict]):
        """保存详细报告"""
        report_file = Path('final_verification_report.json')
        
        report_data = {
            'timestamp': Path(__file__).stat().st_mtime,
            'total_workflows': len(results),
            'passed': sum(1 for r in results if r['status'] == 'pass'),
            'failed': sum(1 for r in results if r['status'] == 'fail'),
            'results': results
        }
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 详细报告已保存到: {report_file}")


def main():
    """主函数"""
    verifier = FinalVerification()
    verifier.run_verification()


if __name__ == '__main__':
    main()

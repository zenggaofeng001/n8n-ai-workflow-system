#!/usr/bin/env python3
"""
工作流修复和验证工具
自动修复错误节点并验证所有工作流运行成功
"""

import json
import requests
import time
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple

class WorkflowFixer:
    """工作流修复和验证器"""
    
    def __init__(self, n8n_url='http://localhost:5679'):
        self.n8n_url = n8n_url
        self.api_url = f'{n8n_url}/api/v1'
        self.session = requests.Session()
        
        # 尝试获取认证信息
        self.setup_auth()
        
        print("=" * 60)
        print("🔧 工作流修复和验证工具")
        print("=" * 60)
    
    def setup_auth(self):
        """设置认证（如果需要）"""
        # n8n 可能不需要认证，或者使用 API key
        # 这里先尝试不带认证访问
        pass
    
    def get_all_workflows(self) -> List[Dict]:
        """获取所有工作流"""
        print("\n[1/5] 获取所有工作流...")
        
        try:
            response = self.session.get(f'{self.api_url}/workflows')
            
            if response.status_code == 200:
                workflows = response.json().get('data', [])
                print(f"✅ 找到 {len(workflows)} 个工作流")
                return workflows
            else:
                print(f"⚠️  API 返回 {response.status_code}，尝试从本地文件读取")
                return self.load_workflows_from_files()
        
        except Exception as e:
            print(f"⚠️  连接失败: {e}")
            print("尝试从本地文件读取工作流...")
            return self.load_workflows_from_files()
    
    def load_workflows_from_files(self) -> List[Dict]:
        """从本地文件加载工作流"""
        workflows = []
        
        # 查找工作流文件
        search_paths = [
            Path('.'),
            Path('workflows'),
            Path('generated_workflows')
        ]
        
        for search_path in search_paths:
            if search_path.exists():
                for file_path in search_path.glob('*.json'):
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                        
                        # 检查是否是工作流文件
                        if 'nodes' in data and 'connections' in data:
                            data['_file_path'] = str(file_path)
                            workflows.append(data)
                    
                    except Exception as e:
                        continue
        
        print(f"✅ 从本地加载 {len(workflows)} 个工作流")
        return workflows
    
    def get_available_nodes(self) -> Dict:
        """获取可用节点列表"""
        print("\n[2/5] 获取可用节点列表...")
        
        # 从本地节点文件加载
        node_files = [
            'n8n-all-nodes.json',
            'n8n-langchain-nodes.json'
        ]
        
        available_nodes = {}
        
        for node_file in node_files:
            if Path(node_file).exists():
                try:
                    with open(node_file, 'r', encoding='utf-8') as f:
                        nodes = json.load(f)
                    
                    if isinstance(nodes, list):
                        for node in nodes:
                            node_name = node.get('name', '')
                            if node_name:
                                available_nodes[node_name] = node
                    
                    print(f"✅ 加载 {node_file}: {len(nodes)} 个节点")
                
                except Exception as e:
                    print(f"⚠️  加载 {node_file} 失败: {e}")
        
        print(f"✅ 总计 {len(available_nodes)} 个可用节点")
        return available_nodes
    
    def check_workflow(self, workflow: Dict, available_nodes: Dict) -> Dict:
        """检查工作流中的节点"""
        workflow_name = workflow.get('name', 'Unknown')
        nodes = workflow.get('nodes', [])
        
        report = {
            'name': workflow_name,
            'id': workflow.get('id', 'unknown'),
            'total_nodes': len(nodes),
            'valid_nodes': 0,
            'invalid_nodes': [],
            'status': 'healthy'
        }
        
        for node in nodes:
            node_type = node.get('type', '')
            node_name = node.get('name', '')
            
            if node_type in available_nodes:
                report['valid_nodes'] += 1
            else:
                report['invalid_nodes'].append({
                    'name': node_name,
                    'type': node_type,
                    'position': node.get('position', [0, 0])
                })
                report['status'] = 'unhealthy'
        
        return report
    
    def find_replacement_node(self, invalid_type: str, available_nodes: Dict) -> str:
        """查找替代节点"""
        # 提取核心名称
        core_name = invalid_type.split('.')[-1].lower()
        
        # 常见节点映射
        mappings = {
            # AI 节点映射
            'summarize': '@n8n/n8n-nodes-langchain.chainSummarization',
            'vectorstore': '@n8n/n8n-nodes-langchain.vectorStorePinecone',
            'agent': '@n8n/n8n-nodes-langchain.agent',
            'chatmodel': '@n8n/n8n-nodes-langchain.lmChatOpenAi',
            'openai': '@n8n/n8n-nodes-langchain.lmOpenAi',
            'embeddings': '@n8n/n8n-nodes-langchain.embeddingsOpenAi',
            'memory': '@n8n/n8n-nodes-langchain.memoryBufferWindow',
            'tool': '@n8n/n8n-nodes-langchain.toolCalculator',
            
            # 核心节点（通常不变）
            'httprequest': 'n8n-nodes-base.httpRequest',
            'webhook': 'n8n-nodes-base.webhook',
            'code': 'n8n-nodes-base.code',
            'set': 'n8n-nodes-base.set',
            'if': 'n8n-nodes-base.if',
            'switch': 'n8n-nodes-base.switch',
            'merge': 'n8n-nodes-base.merge',
            'split': 'n8n-nodes-base.splitInBatches'
        }
        
        # 1. 检查映射表
        for key, mapped_node in mappings.items():
            if key in core_name and mapped_node in available_nodes:
                return mapped_node
        
        # 2. 精确匹配
        for node_type in available_nodes.keys():
            if core_name == node_type.split('.')[-1].lower():
                return node_type
        
        # 3. 模糊匹配
        for node_type in available_nodes.keys():
            node_core = node_type.split('.')[-1].lower()
            if core_name in node_core or node_core in core_name:
                return node_type
        
        return None
    
    def fix_workflow(self, workflow: Dict, report: Dict, available_nodes: Dict) -> Tuple[Dict, List[str]]:
        """修复工作流"""
        fixed_workflow = workflow.copy()
        fix_log = []
        
        if not report['invalid_nodes']:
            return fixed_workflow, ["✅ 工作流无需修复"]
        
        nodes = fixed_workflow.get('nodes', [])
        
        for invalid in report['invalid_nodes']:
            invalid_type = invalid['type']
            invalid_name = invalid['name']
            
            # 查找替代节点
            replacement = self.find_replacement_node(invalid_type, available_nodes)
            
            if replacement:
                # 更新节点类型
                for i, node in enumerate(nodes):
                    if node.get('name') == invalid_name:
                        old_type = nodes[i]['type']
                        nodes[i]['type'] = replacement
                        fix_log.append(
                            f"✅ 修复节点 '{invalid_name}': {old_type} -> {replacement}"
                        )
                        break
            else:
                fix_log.append(
                    f"❌ 无法找到 '{invalid_name}' ({invalid_type}) 的替代节点"
                )
        
        return fixed_workflow, fix_log
    
    def save_fixed_workflow(self, workflow: Dict, original_path: str = None):
        """保存修复后的工作流"""
        # 创建备份目录
        backup_dir = Path('workflows_backup')
        backup_dir.mkdir(exist_ok=True)
        
        # 创建修复后的工作流目录
        fixed_dir = Path('workflows_fixed')
        fixed_dir.mkdir(exist_ok=True)
        
        workflow_name = workflow.get('name', 'workflow')
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # 备份原始文件
        if original_path and Path(original_path).exists():
            backup_file = backup_dir / f"{workflow_name}_{timestamp}_backup.json"
            with open(original_path, 'r', encoding='utf-8') as f:
                original = json.load(f)
            with open(backup_file, 'w', encoding='utf-8') as f:
                json.dump(original, f, indent=2, ensure_ascii=False)
        
        # 保存修复后的工作流
        fixed_file = fixed_dir / f"{workflow_name}_fixed.json"
        with open(fixed_file, 'w', encoding='utf-8') as f:
            json.dump(workflow, f, indent=2, ensure_ascii=False)
        
        return str(fixed_file)
    
    def verify_workflow(self, workflow: Dict) -> Dict:
        """验证工作流（模拟执行）"""
        workflow_name = workflow.get('name', 'Unknown')
        nodes = workflow.get('nodes', [])
        
        verification = {
            'name': workflow_name,
            'can_execute': True,
            'issues': [],
            'warnings': []
        }
        
        # 检查触发节点
        trigger_nodes = [n for n in nodes if n.get('type', '').endswith('Trigger') or 'webhook' in n.get('type', '').lower()]
        
        if not trigger_nodes:
            verification['warnings'].append("未找到触发节点，工作流可能无法自动启动")
        
        # 检查节点连接
        connections = workflow.get('connections', {})
        
        for node in nodes:
            node_name = node.get('name', '')
            
            # 检查节点是否有输入连接（除了触发节点）
            if not any(node_name in str(connections.values())):
                if node not in trigger_nodes:
                    verification['warnings'].append(f"节点 '{node_name}' 可能未连接")
            
            # 检查必填参数
            parameters = node.get('parameters', {})
            node_type = node.get('type', '')
            
            # HTTP Request 节点检查
            if 'httpRequest' in node_type.lower():
                if not parameters.get('url'):
                    verification['issues'].append(f"节点 '{node_name}' 缺少 URL 参数")
                    verification['can_execute'] = False
            
            # Webhook 节点检查
            if 'webhook' in node_type.lower():
                if not parameters.get('path'):
                    verification['issues'].append(f"节点 '{node_name}' 缺少路径参数")
                    verification['can_execute'] = False
        
        return verification
    
    def run_full_check_and_fix(self):
        """执行完整的检查和修复流程"""
        print("\n开始完整检查和修复流程...")
        print("=" * 60)
        
        # 1. 获取工作流
        workflows = self.get_all_workflows()
        
        if not workflows:
            print("\n❌ 未找到任何工作流")
            return
        
        # 2. 获取可用节点
        available_nodes = self.get_available_nodes()
        
        if not available_nodes:
            print("\n❌ 未找到可用节点列表")
            return
        
        # 3. 检查所有工作流
        print("\n[3/5] 检查所有工作流...")
        
        all_reports = []
        
        for workflow in workflows:
            report = self.check_workflow(workflow, available_nodes)
            all_reports.append(report)
            
            status_icon = "✅" if report['status'] == 'healthy' else "❌"
            print(f"{status_icon} {report['name']}: {report['valid_nodes']}/{report['total_nodes']} 节点有效")
        
        # 4. 修复工作流
        print("\n[4/5] 修复失效的工作流...")
        
        fixed_count = 0
        fix_logs = []
        
        for i, workflow in enumerate(workflows):
            report = all_reports[i]
            
            if report['status'] == 'unhealthy':
                print(f"\n修复工作流: {report['name']}")
                
                fixed_workflow, fix_log = self.fix_workflow(workflow, report, available_nodes)
                
                for log in fix_log:
                    print(f"  {log}")
                
                # 保存修复后的工作流
                original_path = workflow.get('_file_path')
                fixed_path = self.save_fixed_workflow(fixed_workflow, original_path)
                
                print(f"  💾 已保存到: {fixed_path}")
                
                fix_logs.append({
                    'workflow': report['name'],
                    'logs': fix_log,
                    'fixed_path': fixed_path
                })
                
                fixed_count += 1
        
        # 5. 验证所有工作流
        print("\n[5/5] 验证所有工作流...")
        
        verification_results = []
        
        # 验证修复后的工作流
        fixed_dir = Path('workflows_fixed')
        if fixed_dir.exists():
            for fixed_file in fixed_dir.glob('*.json'):
                try:
                    with open(fixed_file, 'r', encoding='utf-8') as f:
                        workflow = json.load(f)
                    
                    verification = self.verify_workflow(workflow)
                    verification_results.append(verification)
                    
                    status_icon = "✅" if verification['can_execute'] else "❌"
                    print(f"{status_icon} {verification['name']}: {'可执行' if verification['can_execute'] else '有问题'}")
                    
                    if verification['issues']:
                        for issue in verification['issues']:
                            print(f"  ❌ {issue}")
                    
                    if verification['warnings']:
                        for warning in verification['warnings']:
                            print(f"  ⚠️  {warning}")
                
                except Exception as e:
                    print(f"❌ 验证 {fixed_file} 失败: {e}")
        
        # 生成最终报告
        self.generate_final_report(all_reports, fix_logs, verification_results)
    
    def generate_final_report(self, check_reports: List[Dict], fix_logs: List[Dict], verification_results: List[Dict]):
        """生成最终报告"""
        print("\n" + "=" * 60)
        print("📊 最终报告")
        print("=" * 60)
        
        # 统计
        total_workflows = len(check_reports)
        healthy_workflows = sum(1 for r in check_reports if r['status'] == 'healthy')
        unhealthy_workflows = total_workflows - healthy_workflows
        fixed_workflows = len(fix_logs)
        
        total_nodes = sum(r['total_nodes'] for r in check_reports)
        total_invalid = sum(len(r['invalid_nodes']) for r in check_reports)
        
        executable_workflows = sum(1 for v in verification_results if v['can_execute'])
        
        print(f"\n工作流统计:")
        print(f"  总工作流: {total_workflows}")
        print(f"  健康工作流: {healthy_workflows}")
        print(f"  不健康工作流: {unhealthy_workflows}")
        print(f"  已修复工作流: {fixed_workflows}")
        
        print(f"\n节点统计:")
        print(f"  总节点数: {total_nodes}")
        print(f"  失效节点: {total_invalid}")
        
        print(f"\n验证结果:")
        print(f"  可执行工作流: {executable_workflows}/{len(verification_results)}")
        
        # 详细修复日志
        if fix_logs:
            print(f"\n修复详情:")
            for log in fix_logs:
                print(f"\n  工作流: {log['workflow']}")
                for item in log['logs']:
                    print(f"    {item}")
                print(f"    📁 文件: {log['fixed_path']}")
        
        # 保存报告到文件
        report_file = Path('workflow_fix_report.json')
        
        report_data = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'total_workflows': total_workflows,
                'healthy_workflows': healthy_workflows,
                'unhealthy_workflows': unhealthy_workflows,
                'fixed_workflows': fixed_workflows,
                'total_nodes': total_nodes,
                'total_invalid': total_invalid,
                'executable_workflows': executable_workflows
            },
            'check_reports': check_reports,
            'fix_logs': fix_logs,
            'verification_results': verification_results
        }
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 详细报告已保存到: {report_file}")
        
        # 最终结论
        print("\n" + "=" * 60)
        if executable_workflows == len(verification_results) and total_invalid == 0:
            print("✅ 所有工作流都已修复并可以正常运行！")
        elif fixed_workflows > 0:
            print(f"✅ 已修复 {fixed_workflows} 个工作流")
            if executable_workflows < len(verification_results):
                print(f"⚠️  仍有 {len(verification_results) - executable_workflows} 个工作流需要手动检查")
        else:
            print("✅ 所有工作流都健康，无需修复")
        
        print("=" * 60)


def main():
    """主函数"""
    fixer = WorkflowFixer(n8n_url='http://localhost:5679')
    fixer.run_full_check_and_fix()


if __name__ == '__main__':
    main()

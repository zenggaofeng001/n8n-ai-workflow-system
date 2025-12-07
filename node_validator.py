#!/usr/bin/env python3
"""
n8n 节点验证和修复工具
检测失效节点并自动修复
"""

import json
import requests
import logging
from pathlib import Path
from typing import Dict, List, Set, Tuple
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NodeValidator:
    """节点验证器 - 检测和修复失效节点"""
    
    def __init__(self, n8n_url='http://localhost:5678'):
        self.n8n_url = n8n_url
        self.api_url = f'{n8n_url}/api/v1'
        self.types_url = f'{n8n_url}/types/nodes.json'
        
        # 加载本地节点数据
        self.local_nodes = self.load_local_nodes()
        
        # 获取 n8n 实例的真实节点
        self.real_nodes = self.fetch_real_nodes()
        
        logger.info(f"✓ 初始化完成")
        logger.info(f"  本地节点: {len(self.local_nodes)}")
        logger.info(f"  真实节点: {len(self.real_nodes)}")
    
    def load_local_nodes(self) -> Dict:
        """加载本地节点数据"""
        local_nodes = {}
        
        # 从多个来源加载
        sources = [
            'n8n-all-nodes.json',
            'n8n-langchain-nodes.json',
            'complete_knowledge_base/official_nodes/all_nodes.json',
            'n8n_knowledge_base.json'
        ]
        
        for source in sources:
            if Path(source).exists():
                try:
                    with open(source, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        
                    # 处理不同的数据格式
                    if isinstance(data, list):
                        for node in data:
                            node_name = node.get('name', '')
                            if node_name:
                                local_nodes[node_name] = node
                    
                    elif isinstance(data, dict):
                        if 'nodes' in data:
                            local_nodes.update(data['nodes'])
                        else:
                            local_nodes.update(data)
                    
                    logger.info(f"✓ 加载 {source}: {len(local_nodes)} 个节点")
                
                except Exception as e:
                    logger.warning(f"加载 {source} 失败: {e}")
        
        return local_nodes
    
    def fetch_real_nodes(self) -> Dict:
        """从 n8n 实例获取真实的节点列表"""
        logger.info("从 n8n 实例获取真实节点...")
        
        try:
            response = requests.get(self.types_url, timeout=10)
            
            if response.status_code == 200:
                nodes_data = response.json()
                
                real_nodes = {}
                
                # 解析节点数据
                if isinstance(nodes_data, list):
                    for node in nodes_data:
                        node_name = node.get('name', '')
                        if node_name:
                            real_nodes[node_name] = node
                
                elif isinstance(nodes_data, dict):
                    real_nodes = nodes_data
                
                logger.info(f"✓ 获取到 {len(real_nodes)} 个真实节点")
                return real_nodes
            
            else:
                logger.error(f"API 返回 {response.status_code}")
                
        except Exception as e:
            logger.error(f"获取真实节点失败: {e}")
        
        return {}
    
    def validate_node(self, node_name: str) -> Tuple[bool, str]:
        """
        验证单个节点是否有效
        返回: (是否有效, 错误信息)
        """
        # 检查节点是否存在于真实节点中
        if node_name in self.real_nodes:
            return True, "节点有效"
        
        # 检查是否是别名或旧名称
        possible_names = self.find_possible_node_names(node_name)
        if possible_names:
            return False, f"节点可能已重命名，建议使用: {', '.join(possible_names[:3])}"
        
        # 检查是否是社区节点
        if self.is_community_node(node_name):
            return False, "这是社区节点，需要单独安装"
        
        return False, "节点不存在或已被移除"
    
    def find_possible_node_names(self, node_name: str) -> List[str]:
        """查找可能的节点名称（处理重命名情况）"""
        possible_names = []
        
        # 提取节点的核心名称
        core_name = node_name.split('.')[-1].lower()
        
        # 在真实节点中搜索相似名称
        for real_node_name in self.real_nodes.keys():
            real_core_name = real_node_name.split('.')[-1].lower()
            
            # 模糊匹配
            if core_name in real_core_name or real_core_name in core_name:
                possible_names.append(real_node_name)
        
        return possible_names
    
    def is_community_node(self, node_name: str) -> bool:
        """判断是否是社区节点"""
        # 社区节点通常不以 n8n-nodes-base 或 @n8n 开头
        return not (
            node_name.startswith('n8n-nodes-base.') or
            node_name.startswith('@n8n/')
        )
    
    def validate_workflow(self, workflow: Dict) -> Dict:
        """
        验证工作流中的所有节点
        返回验证报告
        """
        report = {
            'workflow_name': workflow.get('name', 'Unknown'),
            'total_nodes': 0,
            'valid_nodes': 0,
            'invalid_nodes': 0,
            'issues': []
        }
        
        nodes = workflow.get('nodes', [])
        report['total_nodes'] = len(nodes)
        
        for node in nodes:
            node_type = node.get('type', '')
            node_name = node.get('name', '')
            
            is_valid, message = self.validate_node(node_type)
            
            if is_valid:
                report['valid_nodes'] += 1
            else:
                report['invalid_nodes'] += 1
                report['issues'].append({
                    'node_name': node_name,
                    'node_type': node_type,
                    'error': message
                })
        
        return report
    
    def fix_workflow(self, workflow: Dict) -> Tuple[Dict, List[str]]:
        """
        自动修复工作流中的失效节点
        返回: (修复后的工作流, 修复日志)
        """
        fixed_workflow = workflow.copy()
        fix_log = []
        
        nodes = fixed_workflow.get('nodes', [])
        
        for i, node in enumerate(nodes):
            node_type = node.get('type', '')
            node_name = node.get('name', '')
            
            is_valid, message = self.validate_node(node_type)
            
            if not is_valid:
                # 尝试查找替代节点
                possible_names = self.find_possible_node_names(node_type)
                
                if possible_names:
                    # 使用第一个匹配的节点
                    new_node_type = possible_names[0]
                    nodes[i]['type'] = new_node_type
                    
                    fix_log.append(
                        f"✓ 修复节点 '{node_name}': {node_type} -> {new_node_type}"
                    )
                else:
                    fix_log.append(
                        f"✗ 无法修复节点 '{node_name}': {message}"
                    )
        
        return fixed_workflow, fix_log
    
    def scan_all_workflows(self, workflows_dir='workflows') -> Dict:
        """
        扫描所有工作流，生成验证报告
        """
        logger.info("=" * 60)
        logger.info("扫描所有工作流...")
        logger.info("=" * 60)
        
        scan_report = {
            'scan_time': datetime.now().isoformat(),
            'total_workflows': 0,
            'workflows_with_issues': 0,
            'total_invalid_nodes': 0,
            'workflows': []
        }
        
        workflows_path = Path(workflows_dir)
        
        if not workflows_path.exists():
            logger.warning(f"工作流目录不存在: {workflows_dir}")
            return scan_report
        
        # 扫描所有 JSON 文件
        for workflow_file in workflows_path.glob('*.json'):
            try:
                with open(workflow_file, 'r', encoding='utf-8') as f:
                    workflow = json.load(f)
                
                # 验证工作流
                report = self.validate_workflow(workflow)
                report['file'] = str(workflow_file)
                
                scan_report['workflows'].append(report)
                scan_report['total_workflows'] += 1
                
                if report['invalid_nodes'] > 0:
                    scan_report['workflows_with_issues'] += 1
                    scan_report['total_invalid_nodes'] += report['invalid_nodes']
                
            except Exception as e:
                logger.error(f"处理 {workflow_file} 失败: {e}")
        
        return scan_report
    
    def generate_report(self, scan_report: Dict) -> str:
        """生成可读的验证报告"""
        lines = []
        lines.append("=" * 60)
        lines.append("n8n 节点验证报告")
        lines.append("=" * 60)
        lines.append(f"扫描时间: {scan_report['scan_time']}")
        lines.append(f"总工作流数: {scan_report['total_workflows']}")
        lines.append(f"有问题的工作流: {scan_report['workflows_with_issues']}")
        lines.append(f"失效节点总数: {scan_report['total_invalid_nodes']}")
        lines.append("=" * 60)
        
        # 详细问题列表
        if scan_report['workflows_with_issues'] > 0:
            lines.append("\n问题详情:")
            lines.append("-" * 60)
            
            for workflow_report in scan_report['workflows']:
                if workflow_report['invalid_nodes'] > 0:
                    lines.append(f"\n工作流: {workflow_report['workflow_name']}")
                    lines.append(f"文件: {workflow_report['file']}")
                    lines.append(f"失效节点: {workflow_report['invalid_nodes']}/{workflow_report['total_nodes']}")
                    
                    for issue in workflow_report['issues']:
                        lines.append(f"  ✗ {issue['node_name']} ({issue['node_type']})")
                        lines.append(f"    {issue['error']}")
        
        else:
            lines.append("\n✓ 所有工作流节点都有效！")
        
        lines.append("\n" + "=" * 60)
        
        return "\n".join(lines)
    
    def sync_local_nodes(self):
        """同步本地节点数据库"""
        logger.info("同步本地节点数据库...")
        
        if not self.real_nodes:
            logger.error("无法获取真实节点，同步失败")
            return False
        
        # 保存到本地
        output_file = 'n8n-validated-nodes.json'
        
        data = {
            'last_sync': datetime.now().isoformat(),
            'total_nodes': len(self.real_nodes),
            'source': 'n8n instance',
            'nodes': self.real_nodes
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✓ 节点数据已同步到: {output_file}")
        return True
    
    def check_node_updates(self) -> Dict:
        """检查节点更新"""
        logger.info("检查节点更新...")
        
        updates = {
            'new_nodes': [],
            'removed_nodes': [],
            'renamed_nodes': []
        }
        
        # 查找新节点
        for node_name in self.real_nodes.keys():
            if node_name not in self.local_nodes:
                updates['new_nodes'].append(node_name)
        
        # 查找已移除的节点
        for node_name in self.local_nodes.keys():
            if node_name not in self.real_nodes:
                # 检查是否是重命名
                possible_names = self.find_possible_node_names(node_name)
                if possible_names:
                    updates['renamed_nodes'].append({
                        'old_name': node_name,
                        'possible_new_names': possible_names
                    })
                else:
                    updates['removed_nodes'].append(node_name)
        
        logger.info(f"✓ 新增节点: {len(updates['new_nodes'])}")
        logger.info(f"✓ 移除节点: {len(updates['removed_nodes'])}")
        logger.info(f"✓ 重命名节点: {len(updates['renamed_nodes'])}")
        
        return updates


def main():
    """主函数"""
    print("\n🔍 n8n 节点验证和修复工具")
    print("=" * 60)
    print("检测失效节点并自动修复")
    print("=" * 60)
    
    # 初始化验证器
    validator = NodeValidator()
    
    print("\n功能:")
    print("1. 验证单个节点")
    print("2. 扫描所有工作流")
    print("3. 修复工作流")
    print("4. 同步节点数据库")
    print("5. 检查节点更新")
    print("=" * 60)
    
    choice = input("\n请选择操作 (1-5): ").strip()
    
    if choice == '1':
        node_name = input("请输入节点名称: ").strip()
        is_valid, message = validator.validate_node(node_name)
        
        if is_valid:
            print(f"\n✓ {message}")
        else:
            print(f"\n✗ {message}")
    
    elif choice == '2':
        scan_report = validator.scan_all_workflows()
        report_text = validator.generate_report(scan_report)
        
        print(report_text)
        
        # 保存报告
        with open('node_validation_report.txt', 'w', encoding='utf-8') as f:
            f.write(report_text)
        
        print(f"\n✓ 报告已保存到: node_validation_report.txt")
    
    elif choice == '3':
        workflow_file = input("请输入工作流文件路径: ").strip()
        
        try:
            with open(workflow_file, 'r', encoding='utf-8') as f:
                workflow = json.load(f)
            
            fixed_workflow, fix_log = validator.fix_workflow(workflow)
            
            print("\n修复日志:")
            for log in fix_log:
                print(f"  {log}")
            
            # 保存修复后的工作流
            output_file = workflow_file.replace('.json', '_fixed.json')
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(fixed_workflow, f, indent=2, ensure_ascii=False)
            
            print(f"\n✓ 修复后的工作流已保存到: {output_file}")
        
        except Exception as e:
            print(f"\n✗ 修复失败: {e}")
    
    elif choice == '4':
        validator.sync_local_nodes()
    
    elif choice == '5':
        updates = validator.check_node_updates()
        
        print("\n节点更新:")
        print(f"  新增: {len(updates['new_nodes'])} 个")
        print(f"  移除: {len(updates['removed_nodes'])} 个")
        print(f"  重命名: {len(updates['renamed_nodes'])} 个")
        
        if updates['new_nodes']:
            print("\n新增节点:")
            for node in updates['new_nodes'][:10]:
                print(f"  + {node}")
        
        if updates['removed_nodes']:
            print("\n移除节点:")
            for node in updates['removed_nodes'][:10]:
                print(f"  - {node}")
        
        if updates['renamed_nodes']:
            print("\n可能重命名的节点:")
            for item in updates['renamed_nodes'][:5]:
                print(f"  {item['old_name']}")
                print(f"    -> {', '.join(item['possible_new_names'][:2])}")
    
    else:
        print("无效选择")


if __name__ == '__main__':
    main()

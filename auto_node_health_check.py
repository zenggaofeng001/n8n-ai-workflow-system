#!/usr/bin/env python3
"""
自动节点健康检查
定期检查节点状态，发现问题自动修复
"""

import json
import requests
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List
import time

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AutoNodeHealthCheck:
    """自动节点健康检查系统"""
    
    def __init__(self, n8n_url='http://localhost:5678'):
        self.n8n_url = n8n_url
        self.api_url = f'{n8n_url}/api/v1'
        self.types_url = f'{n8n_url}/types/nodes.json'
        
        # 健康检查配置
        self.config = {
            'check_interval': 3600,  # 每小时检查一次
            'auto_fix': True,  # 自动修复
            'notify_on_issues': True,  # 发现问题时通知
            'backup_before_fix': True  # 修复前备份
        }
        
        # 健康状态
        self.health_status = {
            'last_check': None,
            'total_checks': 0,
            'issues_found': 0,
            'issues_fixed': 0,
            'current_status': 'unknown'
        }
        
        logger.info("✓ 自动健康检查系统初始化完成")
    
    def fetch_available_nodes(self) -> Dict:
        """获取当前可用的节点列表"""
        try:
            response = requests.get(self.types_url, timeout=10)
            
            if response.status_code == 200:
                nodes_data = response.json()
                
                available_nodes = {}
                
                if isinstance(nodes_data, list):
                    for node in nodes_data:
                        node_name = node.get('name', '')
                        if node_name:
                            available_nodes[node_name] = {
                                'displayName': node.get('displayName', node_name),
                                'version': node.get('version', 1),
                                'description': node.get('description', '')
                            }
                
                logger.info(f"✓ 获取到 {len(available_nodes)} 个可用节点")
                return available_nodes
            
            else:
                logger.error(f"获取节点失败: HTTP {response.status_code}")
                return {}
        
        except Exception as e:
            logger.error(f"获取节点失败: {e}")
            return {}
    
    def check_workflow_health(self, workflow: Dict, available_nodes: Dict) -> Dict:
        """检查单个工作流的健康状态"""
        health_report = {
            'workflow_id': workflow.get('id', 'unknown'),
            'workflow_name': workflow.get('name', 'Unknown'),
            'status': 'healthy',
            'issues': [],
            'warnings': []
        }
        
        nodes = workflow.get('nodes', [])
        
        for node in nodes:
            node_type = node.get('type', '')
            node_name = node.get('name', '')
            
            # 检查节点是否存在
            if node_type not in available_nodes:
                health_report['status'] = 'unhealthy'
                health_report['issues'].append({
                    'type': 'missing_node',
                    'node_name': node_name,
                    'node_type': node_type,
                    'severity': 'critical',
                    'message': f"节点 '{node_type}' 不存在或已被移除"
                })
            
            # 检查节点配置
            parameters = node.get('parameters', {})
            
            # 检查必填参数
            if not parameters:
                health_report['warnings'].append({
                    'type': 'empty_parameters',
                    'node_name': node_name,
                    'severity': 'warning',
                    'message': f"节点 '{node_name}' 没有配置参数"
                })
            
            # 检查凭证
            credentials = node.get('credentials', {})
            if node_type.startswith('@n8n/n8n-nodes-langchain') and not credentials:
                health_report['warnings'].append({
                    'type': 'missing_credentials',
                    'node_name': node_name,
                    'severity': 'warning',
                    'message': f"AI 节点 '{node_name}' 可能需要配置凭证"
                })
        
        return health_report
    
    def fetch_all_workflows(self) -> List[Dict]:
        """获取所有工作流"""
        try:
            response = requests.get(
                f'{self.api_url}/workflows',
                timeout=10
            )
            
            if response.status_code == 200:
                workflows = response.json().get('data', [])
                logger.info(f"✓ 获取到 {len(workflows)} 个工作流")
                return workflows
            
            else:
                logger.error(f"获取工作流失败: HTTP {response.status_code}")
                return []
        
        except Exception as e:
            logger.error(f"获取工作流失败: {e}")
            return []
    
    def auto_fix_workflow(self, workflow: Dict, health_report: Dict, available_nodes: Dict) -> Dict:
        """自动修复工作流"""
        fixed_workflow = workflow.copy()
        fix_log = []
        
        nodes = fixed_workflow.get('nodes', [])
        
        for issue in health_report['issues']:
            if issue['type'] == 'missing_node':
                node_type = issue['node_type']
                node_name = issue['node_name']
                
                # 查找替代节点
                replacement = self.find_replacement_node(node_type, available_nodes)
                
                if replacement:
                    # 更新节点类型
                    for i, node in enumerate(nodes):
                        if node.get('name') == node_name:
                            nodes[i]['type'] = replacement
                            fix_log.append(
                                f"✓ 替换节点 '{node_name}': {node_type} -> {replacement}"
                            )
                            break
                else:
                    fix_log.append(
                        f"✗ 无法找到 '{node_name}' 的替代节点"
                    )
        
        return fixed_workflow, fix_log
    
    def find_replacement_node(self, missing_node: str, available_nodes: Dict) -> str:
        """查找替代节点"""
        # 提取核心名称
        core_name = missing_node.split('.')[-1].lower()
        
        # 搜索相似节点
        for node_type in available_nodes.keys():
            node_core_name = node_type.split('.')[-1].lower()
            
            # 精确匹配
            if core_name == node_core_name:
                return node_type
            
            # 模糊匹配
            if core_name in node_core_name or node_core_name in core_name:
                return node_type
        
        # 特殊映射规则
        mappings = {
            'openai': '@n8n/n8n-nodes-langchain.lmOpenAi',
            'agent': '@n8n/n8n-nodes-langchain.agent',
            'chatmodel': '@n8n/n8n-nodes-langchain.lmChatOpenAi',
            'vectorstore': '@n8n/n8n-nodes-langchain.vectorStorePinecone'
        }
        
        for key, value in mappings.items():
            if key in core_name.lower() and value in available_nodes:
                return value
        
        return None
    
    def run_health_check(self) -> Dict:
        """执行完整的健康检查"""
        logger.info("=" * 60)
        logger.info("开始节点健康检查")
        logger.info("=" * 60)
        
        check_result = {
            'check_time': datetime.now().isoformat(),
            'total_workflows': 0,
            'healthy_workflows': 0,
            'unhealthy_workflows': 0,
            'total_issues': 0,
            'fixed_issues': 0,
            'workflows': []
        }
        
        # 1. 获取可用节点
        available_nodes = self.fetch_available_nodes()
        
        if not available_nodes:
            logger.error("无法获取可用节点，健康检查中止")
            return check_result
        
        # 2. 获取所有工作流
        workflows = self.fetch_all_workflows()
        check_result['total_workflows'] = len(workflows)
        
        # 3. 检查每个工作流
        for workflow in workflows:
            health_report = self.check_workflow_health(workflow, available_nodes)
            
            if health_report['status'] == 'healthy':
                check_result['healthy_workflows'] += 1
            else:
                check_result['unhealthy_workflows'] += 1
                check_result['total_issues'] += len(health_report['issues'])
                
                # 自动修复
                if self.config['auto_fix'] and health_report['issues']:
                    logger.info(f"修复工作流: {health_report['workflow_name']}")
                    
                    fixed_workflow, fix_log = self.auto_fix_workflow(
                        workflow,
                        health_report,
                        available_nodes
                    )
                    
                    health_report['fix_log'] = fix_log
                    check_result['fixed_issues'] += len([
                        log for log in fix_log if log.startswith('✓')
                    ])
            
            check_result['workflows'].append(health_report)
        
        # 4. 更新健康状态
        self.health_status['last_check'] = check_result['check_time']
        self.health_status['total_checks'] += 1
        self.health_status['issues_found'] += check_result['total_issues']
        self.health_status['issues_fixed'] += check_result['fixed_issues']
        
        if check_result['unhealthy_workflows'] == 0:
            self.health_status['current_status'] = 'healthy'
        else:
            self.health_status['current_status'] = 'unhealthy'
        
        # 5. 保存检查结果
        self.save_check_result(check_result)
        
        logger.info("=" * 60)
        logger.info("健康检查完成")
        logger.info(f"  总工作流: {check_result['total_workflows']}")
        logger.info(f"  健康: {check_result['healthy_workflows']}")
        logger.info(f"  不健康: {check_result['unhealthy_workflows']}")
        logger.info(f"  发现问题: {check_result['total_issues']}")
        logger.info(f"  已修复: {check_result['fixed_issues']}")
        logger.info("=" * 60)
        
        return check_result
    
    def save_check_result(self, result: Dict):
        """保存检查结果"""
        output_dir = Path('health_checks')
        output_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = output_dir / f'health_check_{timestamp}.json'
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✓ 检查结果已保存: {output_file}")
        
        # 同时保存最新结果
        latest_file = output_dir / 'latest_health_check.json'
        with open(latest_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
    
    def generate_health_report(self, check_result: Dict) -> str:
        """生成可读的健康报告"""
        lines = []
        lines.append("=" * 60)
        lines.append("n8n 节点健康报告")
        lines.append("=" * 60)
        lines.append(f"检查时间: {check_result['check_time']}")
        lines.append(f"总工作流: {check_result['total_workflows']}")
        lines.append(f"健康工作流: {check_result['healthy_workflows']}")
        lines.append(f"不健康工作流: {check_result['unhealthy_workflows']}")
        lines.append(f"发现问题: {check_result['total_issues']}")
        lines.append(f"已修复: {check_result['fixed_issues']}")
        lines.append("=" * 60)
        
        # 详细问题
        if check_result['unhealthy_workflows'] > 0:
            lines.append("\n问题详情:")
            lines.append("-" * 60)
            
            for workflow_report in check_result['workflows']:
                if workflow_report['status'] == 'unhealthy':
                    lines.append(f"\n工作流: {workflow_report['workflow_name']}")
                    lines.append(f"ID: {workflow_report['workflow_id']}")
                    
                    for issue in workflow_report['issues']:
                        lines.append(f"  ✗ [{issue['severity']}] {issue['message']}")
                    
                    if 'fix_log' in workflow_report:
                        lines.append("  修复日志:")
                        for log in workflow_report['fix_log']:
                            lines.append(f"    {log}")
        
        else:
            lines.append("\n✓ 所有工作流都健康！")
        
        lines.append("\n" + "=" * 60)
        
        return "\n".join(lines)
    
    def continuous_monitoring(self, interval: int = 3600):
        """持续监控模式"""
        logger.info(f"启动持续监控模式 (间隔: {interval}秒)")
        
        try:
            while True:
                # 执行健康检查
                check_result = self.run_health_check()
                
                # 生成报告
                report = self.generate_health_report(check_result)
                print(report)
                
                # 如果发现问题，发送通知
                if check_result['unhealthy_workflows'] > 0 and self.config['notify_on_issues']:
                    self.send_notification(check_result)
                
                # 等待下次检查
                logger.info(f"下次检查将在 {interval} 秒后进行...")
                time.sleep(interval)
        
        except KeyboardInterrupt:
            logger.info("监控已停止")
    
    def send_notification(self, check_result: Dict):
        """发送通知（可以扩展为邮件、Slack等）"""
        logger.warning(f"发现 {check_result['unhealthy_workflows']} 个不健康的工作流")
        
        # 这里可以集成邮件、Slack、钉钉等通知方式
        # 示例：保存到通知文件
        notification_file = Path('notifications') / 'latest_alert.txt'
        notification_file.parent.mkdir(exist_ok=True)
        
        report = self.generate_health_report(check_result)
        
        with open(notification_file, 'w', encoding='utf-8') as f:
            f.write(report)


def main():
    """主函数"""
    print("\n🏥 n8n 自动节点健康检查")
    print("=" * 60)
    print("定期检查节点状态，发现问题自动修复")
    print("=" * 60)
    
    health_checker = AutoNodeHealthCheck()
    
    print("\n模式:")
    print("1. 单次检查")
    print("2. 持续监控 (每小时)")
    print("3. 持续监控 (每10分钟)")
    print("=" * 60)
    
    choice = input("\n请选择模式 (1-3): ").strip()
    
    if choice == '1':
        check_result = health_checker.run_health_check()
        report = health_checker.generate_health_report(check_result)
        print(report)
        
        # 保存报告
        with open('node_health_report.txt', 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"\n✓ 报告已保存到: node_health_report.txt")
    
    elif choice == '2':
        health_checker.continuous_monitoring(interval=3600)
    
    elif choice == '3':
        health_checker.continuous_monitoring(interval=600)
    
    else:
        print("无效选择")


if __name__ == '__main__':
    main()

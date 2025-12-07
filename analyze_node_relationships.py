"""
分析节点之间的逻辑关系
从实际工作流和节点定义中提取关系
"""

import json
import os
from typing import Dict, List, Set, Tuple
from collections import defaultdict, Counter
import subprocess

class NodeRelationshipAnalyzer:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        self.docker_container = "n8n-setup-n8n-1"
        
        # 加载节点数据
        self.nodes = self.load_nodes()
        
        # 关系数据
        self.connections = defaultdict(lambda: defaultdict(int))
        self.common_sequences = []
        self.node_categories = {}
        
    def load_nodes(self) -> Dict:
        """加载节点信息"""
        nodes_file = f"{self.base_dir}/official_nodes/nodes_complete.json"
        
        if os.path.exists(nodes_file):
            with open(nodes_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('nodes', {})
        
        return {}
    
    def extract_workflows_from_docker(self) -> List[Dict]:
        """从 Docker 容器提取工作流"""
        print("🐳 从 Docker 提取工作流...")
        
        workflows = []
        
        try:
            # 查找工作流文件
            cmd = 'find /home/node/.n8n -name "*.json" -path "*/workflows/*" 2>/dev/null'
            result = subprocess.run(
                ['docker', 'exec', self.docker_container, 'sh', '-c', cmd],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                workflow_files = result.stdout.strip().split('\n')
                
                print(f"  找到 {len(workflow_files)} 个工作流文件")
                
                for wf_file in workflow_files[:50]:  # 限制数量
                    if wf_file:
                        # 读取工作流内容
                        result = subprocess.run(
                            ['docker', 'exec', self.docker_container, 'cat', wf_file],
                            capture_output=True,
                            text=True,
                            timeout=5
                        )
                        
                        if result.returncode == 0:
                            try:
                                workflow = json.loads(result.stdout)
                                workflows.append(workflow)
                            except:
                                pass
        
        except Exception as e:
            print(f"  ⚠️  提取失败: {e}")
        
        print(f"✅ 成功提取 {len(workflows)} 个工作流")
        return workflows
    
    def analyze_workflow_connections(self, workflows: List[Dict]):
        """分析工作流中的节点连接"""
        print("\n🔗 分析节点连接...")
        
        for workflow in workflows:
            nodes = workflow.get('nodes', [])
            connections = workflow.get('connections', {})
            
            # 构建节点映射
            node_map = {node.get('name'): node.get('type') for node in nodes}
            
            # 分析连接
            for source_name, conn_data in connections.items():
                source_type = node_map.get(source_name, '')
                
                if not source_type:
                    continue
                
                # 获取所有目标节点
                main_conns = conn_data.get('main', [[]])
                
                for conn_list in main_conns:
                    for conn in conn_list:
                        target_name = conn.get('node', '')
                        target_type = node_map.get(target_name, '')
                        
                        if target_type:
                            # 记录连接
                            self.connections[source_type][target_type] += 1
        
        print(f"✅ 分析了 {len(self.connections)} 个节点的连接")
    
    def find_common_sequences(self, workflows: List[Dict]) -> List[Dict]:
        """查找常见的节点序列"""
        print("\n📊 查找常见节点序列...")
        
        sequences = []
        sequence_counter = Counter()
        
        for workflow in workflows:
            nodes = workflow.get('nodes', [])
            connections = workflow.get('connections', {})
            
            # 构建节点类型列表
            node_types = [node.get('type', '') for node in nodes]
            
            # 提取 2-3 节点序列
            for i in range(len(node_types) - 1):
                # 2节点序列
                seq2 = tuple(node_types[i:i+2])
                if all(seq2):
                    sequence_counter[seq2] += 1
                
                # 3节点序列
                if i < len(node_types) - 2:
                    seq3 = tuple(node_types[i:i+3])
                    if all(seq3):
                        sequence_counter[seq3] += 1
        
        # 获取最常见的序列
        for seq, count in sequence_counter.most_common(20):
            sequences.append({
                'sequence': list(seq),
                'count': count,
                'description': self.describe_sequence(seq)
            })
        
        print(f"✅ 找到 {len(sequences)} 个常见序列")
        return sequences
    
    def describe_sequence(self, sequence: Tuple[str]) -> str:
        """描述节点序列"""
        descriptions = {
            ('scheduleTrigger', 'httpRequest'): '定时调用 API',
            ('webhook', 'code'): 'Webhook 数据处理',
            ('httpRequest', 'set'): 'API 响应处理',
            ('code', 'if'): '数据处理后条件判断',
            ('if', 'slack'): '条件通知',
        }
        
        return descriptions.get(sequence, ' → '.join(sequence))
    
    def categorize_nodes_by_function(self):
        """按功能分类节点"""
        print("\n🗂️  节点功能分类...")
        
        categories = {
            'triggers': [],
            'data_sources': [],
            'data_processing': [],
            'ai_ml': [],
            'databases': [],
            'communication': [],
            'storage': [],
            'output': []
        }
        
        for node_name, node_info in self.nodes.items():
            # 触发器
            if 'trigger' in node_name.lower():
                categories['triggers'].append(node_name)
            
            # AI/ML
            elif any(x in node_name.lower() for x in ['langchain', 'openai', 'ai', 'llm']):
                categories['ai_ml'].append(node_name)
            
            # 数据处理
            elif any(x in node_name.lower() for x in ['code', 'function', 'set', 'if', 'switch', 'merge']):
                categories['data_processing'].append(node_name)
            
            # 数据库
            elif any(x in node_name.lower() for x in ['postgres', 'mysql', 'mongodb', 'redis', 'database']):
                categories['databases'].append(node_name)
            
            # 通信
            elif any(x in node_name.lower() for x in ['slack', 'email', 'telegram', 'discord']):
                categories['communication'].append(node_name)
            
            # 存储
            elif any(x in node_name.lower() for x in ['s3', 'drive', 'storage', 'file']):
                categories['storage'].append(node_name)
            
            # HTTP/API
            elif 'http' in node_name.lower() or 'api' in node_name.lower():
                categories['data_sources'].append(node_name)
            
            # 输出
            elif any(x in node_name.lower() for x in ['respond', 'webhook']):
                categories['output'].append(node_name)
        
        self.node_categories = categories
        
        print("✅ 分类完成:")
        for cat, nodes in categories.items():
            print(f"  {cat}: {len(nodes)} 个节点")
    
    def build_compatibility_rules(self) -> Dict:
        """构建节点兼容性规则"""
        print("\n🔲 构建兼容性规则...")
        
        rules = {
            'triggers': {
                'can_connect_to': ['all'],
                'cannot_connect_to': [],
                'description': '触发器必须是工作流的起点'
            },
            'ai_ml': {
                'typical_inputs': ['text', 'json', 'structured_data'],
                'typical_outputs': ['text', 'json', 'structured_data'],
                'common_before': ['data_processing', 'data_sources'],
                'common_after': ['output', 'storage', 'communication']
            },
            'data_processing': {
                'can_connect_to': ['all'],
                'description': '数据处理节点可以连接任何节点'
            },
            'databases': {
                'typical_inputs': ['json', 'structured_data'],
                'typical_outputs': ['json', 'array'],
                'common_before': ['data_processing'],
                'common_after': ['data_processing', 'output']
            },
            'communication': {
                'typical_inputs': ['text', 'json'],
                'typical_outputs': ['json', 'status'],
                'common_before': ['data_processing', 'ai_ml'],
                'description': '通常作为工作流的输出节点'
            }
        }
        
        return rules
    
    def generate_node_recommendations(self) -> Dict:
        """生成节点推荐"""
        print("\n💡 生成节点推荐...")
        
        recommendations = {}
        
        for node_name in self.nodes.keys():
            recs = {
                'often_followed_by': [],
                'often_preceded_by': [],
                'alternative_nodes': [],
                'common_patterns': []
            }
            
            # 基于连接数据
            if node_name in self.connections:
                # 最常跟随的节点
                following = self.connections[node_name]
                recs['often_followed_by'] = [
                    {'node': k, 'count': v}
                    for k, v in sorted(following.items(), key=lambda x: x[1], reverse=True)[:5]
                ]
            
            # 查找前置节点
            for source, targets in self.connections.items():
                if node_name in targets:
                    recs['often_preceded_by'].append({
                        'node': source,
                        'count': targets[node_name]
                    })
            
            # 排序前置节点
            recs['often_preceded_by'] = sorted(
                recs['often_preceded_by'],
                key=lambda x: x['count'],
                reverse=True
            )[:5]
            
            recommendations[node_name] = recs
        
        print(f"✅ 生成了 {len(recommendations)} 个节点的推荐")
        return recommendations

    
    def save_all_relationships(self, sequences, rules, recommendations):
        """保存所有关系数据"""
        print("\n💾 保存关系数据...")
        
        # 保存节点连接
        connections_file = f"{self.base_dir}/node_relationships/connections.json"
        os.makedirs(os.path.dirname(connections_file), exist_ok=True)
        
        # 转换为可序列化格式
        connections_data = {
            source: dict(targets)
            for source, targets in self.connections.items()
        }
        
        with open(connections_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_connections': sum(len(t) for t in self.connections.values()),
                'connections': connections_data
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 节点连接已保存")
        
        # 保存常见序列
        sequences_file = f"{self.base_dir}/node_relationships/common_sequences.json"
        
        with open(sequences_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_sequences': len(sequences),
                'sequences': sequences
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 常见序列已保存: {len(sequences)} 个")
        
        # 保存分类
        categories_file = f"{self.base_dir}/node_relationships/categories.json"
        
        with open(categories_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'categories': self.node_categories
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 节点分类已保存")
        
        # 保存兼容性规则
        rules_file = f"{self.base_dir}/node_relationships/compatibility_rules.json"
        
        with open(rules_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'rules': rules
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 兼容性规则已保存")
        
        # 保存推荐
        recommendations_file = f"{self.base_dir}/node_relationships/recommendations.json"
        
        with open(recommendations_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_nodes': len(recommendations),
                'recommendations': recommendations
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 节点推荐已保存: {len(recommendations)} 个节点")
    
    def run(self):
        """执行完整分析"""
        print("="*60)
        print("🔗 节点关系分析系统")
        print("="*60)
        print("\n目标:")
        print("  1. 提取实际工作流")
        print("  2. 分析节点连接")
        print("  3. 查找常见序列")
        print("  4. 节点功能分类")
        print("  5. 兼容性规则")
        print("  6. 节点推荐")
        print("\n" + "="*60 + "\n")
        
        # 1. 提取工作流
        workflows = self.extract_workflows_from_docker()
        
        # 2. 分析连接
        if workflows:
            self.analyze_workflow_connections(workflows)
        
        # 3. 查找序列
        sequences = self.find_common_sequences(workflows) if workflows else []
        
        # 4. 分类节点
        self.categorize_nodes_by_function()
        
        # 5. 构建规则
        rules = self.build_compatibility_rules()
        
        # 6. 生成推荐
        recommendations = self.generate_node_recommendations()
        
        # 7. 保存数据
        self.save_all_relationships(sequences, rules, recommendations)
        
        print("\n" + "="*60)
        print("✅ 分析完成！")
        print("="*60)
        print(f"📊 统计:")
        print(f"  - 工作流: {len(workflows)}")
        print(f"  - 节点连接: {sum(len(t) for t in self.connections.values())}")
        print(f"  - 常见序列: {len(sequences)}")
        print(f"  - 节点推荐: {len(recommendations)}")
        print("="*60 + "\n")


if __name__ == "__main__":
    analyzer = NodeRelationshipAnalyzer()
    analyzer.run()

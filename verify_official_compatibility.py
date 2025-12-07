#!/usr/bin/env python3
"""
验证与官方 n8n AI 的兼容性
1. 对比执行流程
2. 验证节点同步
"""

import json
import requests
from pathlib import Path
from typing import Dict, List

class OfficialCompatibilityVerifier:
    """官方兼容性验证器"""
    
    def __init__(self):
        self.n8n_api = 'http://localhost:5679'
        
        # 官方 n8n AI 的执行步骤（从文档中提取）
        self.official_steps = [
            "1. 分类提示 (Classify Prompt)",
            "2. 获取最佳实践 (Get Best Practices)",
            "3. 搜索节点 (Search Nodes)",
            "4. 获取节点详情 (Get Node Details)",
            "5. 思维规划 (Think/Plan)",
            "6. 添加节点 (Add Nodes)",
            "7. 连接节点 (Connect Nodes)",
            "8. 移除连接 (Remove Connections)",
            "9. 更新节点参数 (Update Node Parameters)",
            "10. 验证工作流 (Validate Workflow)",
            "11. 优化建议 (Optimization Suggestions)",
            "12. 完成 (Complete)"
        ]
        
        # 我们实现的步骤
        self.our_steps = [
            "1. 分析用户意图",
            "2. 加载节点知识库",
            "3. 生成工作流提示词",
            "4. 调用 Gemini API",
            "5. 解析 AI 响应",
            "6. 验证工作流结构",
            "7. 导入到 n8n",
            "8. 返回结果"
        ]
        
        print("=" * 60)
        print("🔍 官方 n8n AI 兼容性验证")
        print("=" * 60)
    
    def compare_execution_flow(self):
        """对比执行流程"""
        print("\n[1/3] 对比执行流程...")
        print("-" * 60)
        
        print("\n官方 n8n AI 执行步骤:")
        for step in self.official_steps:
            print(f"  {step}")
        
        print("\n我们的实现步骤:")
        for step in self.our_steps:
            print(f"  {step}")
        
        print("\n流程对比分析:")
        
        # 分析差异
        differences = {
            "缺失的步骤": [],
            "额外的步骤": [],
            "需要改进": []
        }
        
        # 官方有但我们没有的
        official_features = [
            "获取最佳实践",
            "思维规划（显式）",
            "移除连接（优化）",
            "验证工作流",
            "优化建议"
        ]
        
        for feature in official_features:
            differences["缺失的步骤"].append(feature)
        
        # 我们有但官方流程中不明显的
        our_features = [
            "意图分析",
            "提示词工程"
        ]
        
        for feature in our_features:
            differences["额外的步骤"].append(feature)
        
        # 需要改进的地方
        improvements = [
            "添加最佳实践知识库",
            "实现显式的思维规划步骤",
            "添加工作流验证",
            "实现连接优化",
            "增强优化建议功能"
        ]
        
        differences["需要改进"] = improvements
        
        # 显示结果
        print("\n❌ 缺失的步骤:")
        for item in differences["缺失的步骤"]:
            print(f"   - {item}")
        
        print("\n✅ 额外的步骤:")
        for item in differences["额外的步骤"]:
            print(f"   - {item}")
        
        print("\n🔧 需要改进:")
        for item in differences["需要改进"]:
            print(f"   - {item}")
        
        return differences
    
    def verify_node_sync(self):
        """验证节点同步"""
        print("\n[2/3] 验证节点同步...")
        print("-" * 60)
        
        # 加载本地节点
        local_nodes = self.load_local_nodes()
        
        # 获取 n8n 实例的节点
        n8n_nodes = self.fetch_n8n_nodes()
        
        if not n8n_nodes:
            print("⚠️  无法获取 n8n 节点列表")
            return None
        
        # 对比
        local_set = set(local_nodes.keys())
        n8n_set = set(n8n_nodes.keys())
        
        # 统计
        total_local = len(local_set)
        total_n8n = len(n8n_set)
        common = len(local_set & n8n_set)
        only_local = local_set - n8n_set
        only_n8n = n8n_set - local_set
        
        sync_rate = (common / total_n8n * 100) if total_n8n > 0 else 0
        
        print(f"\n节点统计:")
        print(f"  本地节点: {total_local}")
        print(f"  n8n 节点: {total_n8n}")
        print(f"  共同节点: {common}")
        print(f"  同步率: {sync_rate:.1f}%")
        
        if only_n8n:
            print(f"\n⚠️  n8n 有但本地没有的节点 ({len(only_n8n)} 个):")
            for node in list(only_n8n)[:10]:
                print(f"     - {node}")
            if len(only_n8n) > 10:
                print(f"     ... 还有 {len(only_n8n) - 10} 个")
        
        if only_local:
            print(f"\n⚠️  本地有但 n8n 没有的节点 ({len(only_local)} 个):")
            for node in list(only_local)[:10]:
                print(f"     - {node}")
            if len(only_local) > 10:
                print(f"     ... 还有 {len(only_local) - 10} 个")
        
        return {
            'sync_rate': sync_rate,
            'total_local': total_local,
            'total_n8n': total_n8n,
            'common': common,
            'only_local': list(only_local),
            'only_n8n': list(only_n8n)
        }
    
    def load_local_nodes(self):
        """加载本地节点"""
        nodes = {}
        
        files = [
            'n8n-all-nodes.json',
            'n8n-langchain-nodes.json'
        ]
        
        for file in files:
            if Path(file).exists():
                try:
                    with open(file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    if isinstance(data, list):
                        for node in data:
                            node_name = node.get('name', '')
                            if node_name:
                                nodes[node_name] = node
                
                except Exception as e:
                    print(f"⚠️  加载 {file} 失败: {e}")
        
        return nodes
    
    def fetch_n8n_nodes(self):
        """从 n8n 获取节点列表"""
        try:
            response = requests.get(f'{self.n8n_api}/types/nodes.json', timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                nodes = {}
                
                if isinstance(data, list):
                    for node in data:
                        node_name = node.get('name', '')
                        if node_name:
                            nodes[node_name] = node
                
                return nodes
            else:
                return None
        
        except Exception as e:
            print(f"⚠️  获取 n8n 节点失败: {e}")
            return None
    
    def generate_improvement_plan(self, flow_diff, node_sync):
        """生成改进计划"""
        print("\n[3/3] 生成改进计划...")
        print("-" * 60)
        
        plan = {
            "优先级1 - 关键功能": [],
            "优先级2 - 重要功能": [],
            "优先级3 - 优化功能": []
        }
        
        # 优先级1：关键缺失功能
        if "获取最佳实践" in flow_diff["缺失的步骤"]:
            plan["优先级1 - 关键功能"].append({
                "任务": "实现最佳实践知识库",
                "描述": "从官方模板和社区工作流中提取最佳实践",
                "预计时间": "2-3天"
            })
        
        if "验证工作流" in flow_diff["缺失的步骤"]:
            plan["优先级1 - 关键功能"].append({
                "任务": "添加工作流验证",
                "描述": "验证节点连接、参数完整性、循环依赖等",
                "预计时间": "1-2天"
            })
        
        # 优先级2：重要功能
        if node_sync and node_sync['sync_rate'] < 95:
            plan["优先级2 - 重要功能"].append({
                "任务": "同步节点数据库",
                "描述": f"当前同步率 {node_sync['sync_rate']:.1f}%，需要更新节点列表",
                "预计时间": "1天"
            })
        
        if "思维规划" in flow_diff["缺失的步骤"]:
            plan["优先级2 - 重要功能"].append({
                "任务": "实现显式思维规划",
                "描述": "在生成工作流前，先让 AI 规划结构和逻辑",
                "预计时间": "1-2天"
            })
        
        # 优先级3：优化功能
        if "优化建议" in flow_diff["缺失的步骤"]:
            plan["优先级3 - 优化功能"].append({
                "任务": "增强优化建议",
                "描述": "提供更详细的性能和最佳实践建议",
                "预计时间": "1天"
            })
        
        if "移除连接" in flow_diff["缺失的步骤"]:
            plan["优先级3 - 优化功能"].append({
                "任务": "实现连接优化",
                "描述": "自动移除冗余连接，优化工作流结构",
                "预计时间": "1天"
            })
        
        # 显示计划
        for priority, tasks in plan.items():
            if tasks:
                print(f"\n{priority}:")
                for i, task in enumerate(tasks, 1):
                    print(f"  {i}. {task['任务']}")
                    print(f"     {task['描述']}")
                    print(f"     预计时间: {task['预计时间']}")
        
        return plan
    
    def run_verification(self):
        """运行完整验证"""
        # 1. 对比执行流程
        flow_diff = self.compare_execution_flow()
        
        # 2. 验证节点同步
        node_sync = self.verify_node_sync()
        
        # 3. 生成改进计划
        plan = self.generate_improvement_plan(flow_diff, node_sync)
        
        # 4. 生成总结报告
        self.generate_summary_report(flow_diff, node_sync, plan)
    
    def generate_summary_report(self, flow_diff, node_sync, plan):
        """生成总结报告"""
        print("\n" + "=" * 60)
        print("📊 兼容性验证报告")
        print("=" * 60)
        
        print("\n1. 执行流程兼容性:")
        
        # 计算流程兼容度
        official_count = len(self.official_steps)
        missing_count = len(flow_diff["缺失的步骤"])
        flow_compatibility = ((official_count - missing_count) / official_count * 100)
        
        print(f"   兼容度: {flow_compatibility:.1f}%")
        print(f"   缺失步骤: {missing_count}/{official_count}")
        
        if flow_compatibility >= 80:
            print(f"   评级: ✅ 良好")
        elif flow_compatibility >= 60:
            print(f"   评级: ⚠️  一般")
        else:
            print(f"   评级: ❌ 需要改进")
        
        print("\n2. 节点同步状态:")
        if node_sync:
            print(f"   同步率: {node_sync['sync_rate']:.1f}%")
            print(f"   共同节点: {node_sync['common']}/{node_sync['total_n8n']}")
            
            if node_sync['sync_rate'] >= 95:
                print(f"   评级: ✅ 优秀")
            elif node_sync['sync_rate'] >= 85:
                print(f"   评级: ⚠️  良好")
            else:
                print(f"   评级: ❌ 需要更新")
        else:
            print(f"   评级: ❌ 无法验证")
        
        print("\n3. 改进建议:")
        total_tasks = sum(len(tasks) for tasks in plan.values())
        print(f"   待完成任务: {total_tasks} 个")
        print(f"   预计总时间: 7-12 天")
        
        print("\n4. 总体评估:")
        
        overall_score = (flow_compatibility + (node_sync['sync_rate'] if node_sync else 0)) / 2
        
        if overall_score >= 85:
            print(f"   ✅ 系统已基本实现官方功能 ({overall_score:.1f}%)")
            print(f"   可以正常使用，建议继续优化")
        elif overall_score >= 70:
            print(f"   ⚠️  系统功能基本可用 ({overall_score:.1f}%)")
            print(f"   建议完成优先级1任务")
        else:
            print(f"   ❌ 系统需要重要改进 ({overall_score:.1f}%)")
            print(f"   建议优先完成关键功能")
        
        print("\n" + "=" * 60)
        
        # 保存报告
        report_data = {
            'flow_compatibility': flow_compatibility,
            'node_sync': node_sync,
            'improvement_plan': plan,
            'overall_score': overall_score
        }
        
        with open('official_compatibility_report.json', 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        print("\n📄 详细报告已保存到: official_compatibility_report.json")


def main():
    """主函数"""
    verifier = OfficialCompatibilityVerifier()
    verifier.run_verification()


if __name__ == '__main__':
    main()

"""
知识库自动同步调度器
定期检查并同步官方更新
"""

import schedule
import time
from datetime import datetime
import json
import os
from official_knowledge_sync import OfficialKnowledgeSync

class AutoSyncScheduler:
    def __init__(self):
        self.syncer = OfficialKnowledgeSync()
        self.log_file = "sync_log.json"
        self.load_sync_log()
    
    def load_sync_log(self):
        """加载同步日志"""
        if os.path.exists(self.log_file):
            with open(self.log_file, 'r', encoding='utf-8') as f:
                self.sync_log = json.load(f)
        else:
            self.sync_log = {
                "last_sync": None,
                "sync_history": [],
                "total_syncs": 0
            }
    
    def save_sync_log(self, status: str, details: dict):
        """保存同步日志"""
        sync_record = {
            "timestamp": datetime.now().isoformat(),
            "status": status,
            "details": details
        }
        
        self.sync_log["last_sync"] = sync_record["timestamp"]
        self.sync_log["sync_history"].append(sync_record)
        self.sync_log["total_syncs"] += 1
        
        # 只保留最近 100 条记录
        if len(self.sync_log["sync_history"]) > 100:
            self.sync_log["sync_history"] = self.sync_log["sync_history"][-100:]
        
        with open(self.log_file, 'w', encoding='utf-8') as f:
            json.dump(self.sync_log, f, indent=2, ensure_ascii=False)
    
    def sync_job(self):
        """执行同步任务"""
        print(f"\n{'='*60}")
        print(f"🕐 开始定时同步: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}")
        
        try:
            index = self.syncer.sync_all()
            
            self.save_sync_log("success", {
                "nodes": index["statistics"]["total_nodes"],
                "templates": index["statistics"]["total_templates"],
                "practices": index["statistics"]["total_practices"],
                "use_cases": index["statistics"]["total_use_cases"]
            })
            
            print(f"✅ 同步成功！下次同步时间: {self.get_next_sync_time()}")
            
        except Exception as e:
            print(f"❌ 同步失败: {str(e)}")
            self.save_sync_log("failed", {"error": str(e)})
    
    def get_next_sync_time(self):
        """获取下次同步时间"""
        next_run = schedule.next_run()
        if next_run:
            return next_run.strftime('%Y-%m-%d %H:%M:%S')
        return "未设置"
    
    def start(self, interval_hours: int = 24):
        """启动调度器"""
        print(f"🚀 知识库自动同步调度器已启动")
        print(f"📅 同步间隔: 每 {interval_hours} 小时")
        print(f"⏰ 下次同步: {self.get_next_sync_time()}")
        print(f"{'='*60}\n")
        
        # 立即执行一次同步
        self.sync_job()
        
        # 设置定时任务
        schedule.every(interval_hours).hours.do(self.sync_job)
        
        # 保持运行
        while True:
            schedule.run_pending()
            time.sleep(60)  # 每分钟检查一次

if __name__ == "__main__":
    import sys
    
    # 默认每 24 小时同步一次
    interval = 24
    
    if len(sys.argv) > 1:
        try:
            interval = int(sys.argv[1])
        except ValueError:
            print("⚠️  无效的间隔时间，使用默认值 24 小时")
    
    scheduler = AutoSyncScheduler()
    scheduler.start(interval_hours=interval)

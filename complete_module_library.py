"""
完整的功能模块库
预定义所有常用的功能模块
"""

import json
import os
from typing import Dict, List

class CompleteModuleLibrary:
    def __init__(self):
        self.base_dir = "complete_knowledge_base"
        
    def build_complete_library(self) -> Dict:
        """构建完整的模块库"""
        print("🏗️  构建完整模块库...")
        
        library = {
            'version': '1.0.0',
            'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
            'total_modules': 0,
            'categories': {},
            'modules': {}
        }
        
        # 1. AI 生成类模块
        ai_modules = self.build_ai_modules()
        library['categories']['ai_generation'] = {
            'name': 'AI 生成',
            'description': 'AI 内容生成相关模块',
            'modules': list(ai_modules.keys())
        }
        library['modules'].update(ai_modules)
        
        # 2. 数据处理类模块
        data_modules = self.build_data_modules()
        library['categories']['data_processing'] = {
            'name': '数据处理',
            'description': '数据采集、转换、存储模块',
            'modules': list(data_modules.keys())
        }
        library['modules'].update(data_modules)
        
        # 3. 集成服务类模块
        integration_modules = self.build_integration_modules()
        library['categories']['integration'] = {
            'name': '集成服务',
            'description': '第三方服务集成模块',
            'modules': list(integration_modules.keys())
        }
        library['modules'].update(integration_modules)
        
        # 4. 自动化类模块
        automation_modules = self.build_automation_modules()
        library['categories']['automation'] = {
            'name': '自动化',
            'description': '自动化任务模块',
            'modules': list(automation_modules.keys())
        }
        library['modules'].update(automation_modules)
        
        # 5. 通信类模块
        communication_modules = self.build_communication_modules()
        library['categories']['communication'] = {
            'name': '通信',
            'description': '消息通知模块',
            'modules': list(communication_modules.keys())
        }
        library['modules'].update(communication_modules)
        
        library['total_modules'] = len(library['modules'])
        
        print(f"✅ 完整模块库已构建: {library['total_modules']} 个模块")
        return library
    
    def build_ai_modules(self) -> Dict:
        """构建 AI 生成类模块"""
        return {
            'text_to_image': {
                'name': '文生图模块',
                'description': '文本描述生成图片',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Webhook Trigger'},
                    {'type': 'n8n-nodes-base.openAi', 'name': 'Generate Image', 'operation': 'image'},
                    {'type': 'n8n-nodes-base.respondToWebhook', 'name': 'Return Image'}
                ],
                'inputs': {
                    'prompt': '图片描述文本',
                    'size': '图片尺寸 (1024x1024)',
                    'quality': '图片质量 (standard/hd)'
                },
                'outputs': {
                    'image_url': '生成的图片 URL',
                    'image_data': '图片二进制数据'
                },
                'use_cases': ['AI 绘画', '内容配图', '创意设计'],
                'example_config': {
                    'model': 'dall-e-3',
                    'size': '1024x1024',
                    'quality': 'hd'
                }
            },
            'image_to_image': {
                'name': '图生图模块',
                'description': '图片编辑和转换',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Receive Image'},
                    {'type': 'n8n-nodes-base.readBinaryFile', 'name': 'Read Image'},
                    {'type': 'n8n-nodes-base.openAi', 'name': 'Edit Image'},
                    {'type': 'n8n-nodes-base.respondToWebhook', 'name': 'Return Result'}
                ],
                'inputs': {
                    'image': '原始图片',
                    'prompt': '编辑指令',
                    'mask': '编辑区域遮罩（可选）'
                },
                'outputs': {
                    'edited_image': '编辑后的图片'
                },
                'use_cases': ['图片编辑', '风格转换', '图片修复']
            },
            'image_to_video': {
                'name': '图生视频模块',
                'description': '图片生成视频动画',
                'nodes': [
                    {'type': 'n8n-nodes-base.readBinaryFile', 'name': 'Read Image'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Submit to Video API'},
                    {'type': 'n8n-nodes-base.wait', 'name': 'Wait for Processing'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Video Result'}
                ],
                'inputs': {
                    'image': '输入图片',
                    'duration': '视频时长',
                    'motion': '运动参数'
                },
                'outputs': {
                    'video_url': '生成的视频 URL'
                },
                'use_cases': ['视频创作', '动画生成', '产品展示']
            },
            'ai_chat': {
                'name': 'AI 聊天模块',
                'description': 'AI 对话机器人',
                'nodes': [
                    {'type': '@n8n/n8n-nodes-langchain.chatTrigger', 'name': 'Chat Input'},
                    {'type': '@n8n/n8n-nodes-langchain.agent', 'name': 'AI Agent'},
                    {'type': '@n8n/n8n-nodes-langchain.chat', 'name': 'Chat Output'}
                ],
                'inputs': {
                    'user_message': '用户消息',
                    'context': '对话上下文（可选）'
                },
                'outputs': {
                    'ai_response': 'AI 回复'
                },
                'use_cases': ['智能客服', '虚拟助手', '问答系统']
            },
            'rag_qa': {
                'name': 'RAG 问答模块',
                'description': '基于知识库的智能问答',
                'nodes': [
                    {'type': '@n8n/n8n-nodes-langchain.chatTrigger', 'name': 'Question Input'},
                    {'type': '@n8n/n8n-nodes-langchain.retrieverVectorStore', 'name': 'Search Knowledge'},
                    {'type': '@n8n/n8n-nodes-langchain.agent', 'name': 'Generate Answer'},
                    {'type': '@n8n/n8n-nodes-langchain.chat', 'name': 'Return Answer'}
                ],
                'inputs': {
                    'question': '用户问题',
                    'vector_store': '向量数据库'
                },
                'outputs': {
                    'answer': '基于知识库的回答',
                    'sources': '引用来源'
                },
                'use_cases': ['文档助手', '知识问答', '智能搜索']
            },
            'text_summarization': {
                'name': '文本总结模块',
                'description': 'AI 文本摘要生成',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Input Text'},
                    {'type': '@n8n/n8n-nodes-langchain.chainSummarization', 'name': 'Summarize'},
                    {'type': 'n8n-nodes-base.respondToWebhook', 'name': 'Return Summary'}
                ],
                'inputs': {
                    'text': '长文本内容'
                },
                'outputs': {
                    'summary': '文本摘要'
                },
                'use_cases': ['新闻摘要', '文档总结', '会议纪要']
            },
            'text_translation': {
                'name': 'AI 翻译模块',
                'description': '多语言翻译',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Input Text'},
                    {'type': 'n8n-nodes-base.openAi', 'name': 'Translate'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format Output'},
                    {'type': 'n8n-nodes-base.respondToWebhook', 'name': 'Return Translation'}
                ],
                'inputs': {
                    'text': '原文',
                    'source_lang': '源语言',
                    'target_lang': '目标语言'
                },
                'outputs': {
                    'translated_text': '翻译结果'
                },
                'use_cases': ['内容翻译', '多语言支持', '国际化']
            }
        }
    
    def build_data_modules(self) -> Dict:
        """构建数据处理类模块"""
        return {
            'rss_news_processing': {
                'name': 'RSS 新闻处理模块',
                'description': 'RSS 新闻获取、分割、AI 处理',
                'nodes': [
                    {'type': 'n8n-nodes-base.rssFeedRead', 'name': 'Read RSS'},
                    {'type': 'n8n-nodes-base.splitInBatches', 'name': 'Split Items'},
                    {'type': 'n8n-nodes-base.openAi', 'name': 'AI Process'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format Output'}
                ],
                'inputs': {
                    'rss_url': 'RSS 源 URL'
                },
                'outputs': {
                    'title': '新闻标题',
                    'summary': 'AI 生成摘要',
                    'translated': '翻译内容（可选）'
                },
                'use_cases': ['新闻聚合', '内容翻译', '信息提取']
            },
            'web_scraping': {
                'name': '网页抓取模块',
                'description': '定时抓取网页数据',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Schedule'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Fetch Page'},
                    {'type': 'n8n-nodes-base.htmlExtract', 'name': 'Extract Data'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Clean Data'}
                ],
                'inputs': {
                    'url': '目标网页 URL',
                    'selectors': 'CSS 选择器'
                },
                'outputs': {
                    'extracted_data': '提取的数据'
                },
                'use_cases': ['价格监控', '内容采集', '数据抓取']
            },
            'data_etl': {
                'name': 'ETL 数据处理模块',
                'description': '数据提取、转换、加载',
                'nodes': [
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Extract Data'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Transform Data'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format Data'},
                    {'type': 'n8n-nodes-base.postgres', 'name': 'Load to DB'}
                ],
                'inputs': {
                    'data_source': '数据源 API'
                },
                'outputs': {
                    'db_records': '数据库记录'
                },
                'use_cases': ['数据同步', '数据仓库', '报表生成']
            },
            'file_processing': {
                'name': '文件处理模块',
                'description': '批量文件处理',
                'nodes': [
                    {'type': 'n8n-nodes-base.readBinaryFiles', 'name': 'Read Files'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Process Files'},
                    {'type': 'n8n-nodes-base.writeBinaryFile', 'name': 'Save Files'}
                ],
                'inputs': {
                    'file_path': '文件路径',
                    'operation': '处理操作'
                },
                'outputs': {
                    'processed_files': '处理后的文件'
                },
                'use_cases': ['批量处理', '格式转换', '文件操作']
            },
            'csv_to_database': {
                'name': 'CSV 导入数据库模块',
                'description': 'CSV 文件导入数据库',
                'nodes': [
                    {'type': 'n8n-nodes-base.readBinaryFile', 'name': 'Read CSV'},
                    {'type': 'n8n-nodes-base.spreadsheetFile', 'name': 'Parse CSV'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Transform'},
                    {'type': 'n8n-nodes-base.postgres', 'name': 'Insert to DB'}
                ],
                'inputs': {
                    'csv_file': 'CSV 文件路径'
                },
                'outputs': {
                    'inserted_rows': '插入的行数'
                },
                'use_cases': ['数据导入', '批量入库', '数据迁移']
            }
        }

    
    def build_integration_modules(self) -> Dict:
        """构建集成服务类模块"""
        return {
            'notion_sync': {
                'name': 'Notion 同步模块',
                'description': '数据同步到 Notion',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Schedule'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Data'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Transform'},
                    {'type': 'n8n-nodes-base.notion', 'name': 'Update Notion'}
                ],
                'inputs': {
                    'data_source': '数据源',
                    'notion_database': 'Notion 数据库 ID'
                },
                'outputs': {
                    'notion_pages': '创建/更新的页面'
                },
                'use_cases': ['知识管理', '项目管理', '数据归档']
            },
            'feishu_integration': {
                'name': '飞书集成模块',
                'description': '飞书消息和文档操作',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Trigger'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Format Message'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Send to Feishu'}
                ],
                'inputs': {
                    'message': '消息内容',
                    'webhook_url': '飞书 Webhook URL'
                },
                'outputs': {
                    'send_status': '发送状态'
                },
                'use_cases': ['团队通知', '工作流提醒', '数据推送']
            },
            'airtable_sync': {
                'name': 'Airtable 同步模块',
                'description': '数据同步到 Airtable',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Schedule'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Data'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format'},
                    {'type': 'n8n-nodes-base.airtable', 'name': 'Update Airtable'}
                ],
                'inputs': {
                    'data': '数据记录',
                    'base_id': 'Airtable Base ID',
                    'table_name': '表名'
                },
                'outputs': {
                    'records': '创建/更新的记录'
                },
                'use_cases': ['数据管理', 'CRM', '项目跟踪']
            },
            'google_sheets_sync': {
                'name': 'Google Sheets 同步模块',
                'description': '数据同步到 Google Sheets',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Schedule'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Get Data'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Transform'},
                    {'type': 'n8n-nodes-base.googleSheets', 'name': 'Update Sheet'}
                ],
                'inputs': {
                    'data': '数据',
                    'spreadsheet_id': '表格 ID',
                    'sheet_name': '工作表名'
                },
                'outputs': {
                    'updated_rows': '更新的行数'
                },
                'use_cases': ['数据报表', '协作表格', '数据分析']
            },
            'slack_integration': {
                'name': 'Slack 集成模块',
                'description': 'Slack 消息和文件操作',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Trigger'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Format'},
                    {'type': 'n8n-nodes-base.slack', 'name': 'Send Message'}
                ],
                'inputs': {
                    'message': '消息内容',
                    'channel': '频道'
                },
                'outputs': {
                    'message_ts': '消息时间戳'
                },
                'use_cases': ['团队协作', '通知推送', '机器人']
            }
        }
    
    def build_automation_modules(self) -> Dict:
        """构建自动化类模块"""
        return {
            'email_automation': {
                'name': '邮件自动化模块',
                'description': '邮件自动处理和回复',
                'nodes': [
                    {'type': 'n8n-nodes-base.emailReadImap', 'name': 'Read Email'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Process Email'},
                    {'type': 'n8n-nodes-base.if', 'name': 'Check Condition'},
                    {'type': 'n8n-nodes-base.emailSend', 'name': 'Send Reply'}
                ],
                'inputs': {
                    'email_account': '邮箱账号'
                },
                'outputs': {
                    'processed_emails': '处理的邮件',
                    'replies_sent': '发送的回复'
                },
                'use_cases': ['邮件分类', '自动回复', '邮件转发']
            },
            'scheduled_report': {
                'name': '定时报表模块',
                'description': '定时生成和发送报表',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Daily Schedule'},
                    {'type': 'n8n-nodes-base.postgres', 'name': 'Query Data'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Generate Report'},
                    {'type': 'n8n-nodes-base.emailSend', 'name': 'Send Report'}
                ],
                'inputs': {
                    'schedule': '定时规则',
                    'recipients': '收件人'
                },
                'outputs': {
                    'report': '生成的报表'
                },
                'use_cases': ['日报', '周报', '数据分析']
            },
            'backup_automation': {
                'name': '自动备份模块',
                'description': '定时备份数据',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Schedule'},
                    {'type': 'n8n-nodes-base.postgres', 'name': 'Export Data'},
                    {'type': 'n8n-nodes-base.writeBinaryFile', 'name': 'Save Backup'},
                    {'type': 'n8n-nodes-base.s3', 'name': 'Upload to S3'}
                ],
                'inputs': {
                    'database': '数据库连接',
                    'backup_location': '备份位置'
                },
                'outputs': {
                    'backup_file': '备份文件'
                },
                'use_cases': ['数据备份', '灾难恢复', '版本控制']
            },
            'monitoring_alert': {
                'name': '监控告警模块',
                'description': '系统监控和告警',
                'nodes': [
                    {'type': 'n8n-nodes-base.scheduleTrigger', 'name': 'Check Interval'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Check Status'},
                    {'type': 'n8n-nodes-base.if', 'name': 'Check Threshold'},
                    {'type': 'n8n-nodes-base.slack', 'name': 'Send Alert'}
                ],
                'inputs': {
                    'monitor_url': '监控 URL',
                    'threshold': '告警阈值'
                },
                'outputs': {
                    'alert_sent': '告警状态'
                },
                'use_cases': ['服务监控', '性能监控', '异常告警']
            }
        }
    
    def build_communication_modules(self) -> Dict:
        """构建通信类模块"""
        return {
            'multi_channel_notification': {
                'name': '多渠道通知模块',
                'description': '同时发送到多个通知渠道',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Trigger'},
                    {'type': 'n8n-nodes-base.set', 'name': 'Format Message'},
                    {'type': 'n8n-nodes-base.slack', 'name': 'Send to Slack'},
                    {'type': 'n8n-nodes-base.emailSend', 'name': 'Send Email'},
                    {'type': 'n8n-nodes-base.httpRequest', 'name': 'Send to Feishu'}
                ],
                'inputs': {
                    'message': '通知内容',
                    'channels': '通知渠道列表'
                },
                'outputs': {
                    'delivery_status': '各渠道发送状态'
                },
                'use_cases': ['重要通知', '告警推送', '广播消息']
            },
            'sms_notification': {
                'name': 'SMS 通知模块',
                'description': '短信通知发送',
                'nodes': [
                    {'type': 'n8n-nodes-base.webhook', 'name': 'Trigger'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Format SMS'},
                    {'type': 'n8n-nodes-base.twilio', 'name': 'Send SMS'}
                ],
                'inputs': {
                    'phone_number': '手机号',
                    'message': '短信内容'
                },
                'outputs': {
                    'sms_id': '短信 ID',
                    'status': '发送状态'
                },
                'use_cases': ['验证码', '告警通知', '营销短信']
            },
            'telegram_bot': {
                'name': 'Telegram 机器人模块',
                'description': 'Telegram 消息处理',
                'nodes': [
                    {'type': 'n8n-nodes-base.telegramTrigger', 'name': 'Receive Message'},
                    {'type': 'n8n-nodes-base.code', 'name': 'Process Command'},
                    {'type': 'n8n-nodes-base.telegram', 'name': 'Send Reply'}
                ],
                'inputs': {
                    'bot_token': 'Bot Token',
                    'user_message': '用户消息'
                },
                'outputs': {
                    'bot_reply': '机器人回复'
                },
                'use_cases': ['聊天机器人', '命令处理', '通知推送']
            }
        }
    
    def build_module_combinations(self) -> List[Dict]:
        """构建模块组合方案"""
        return [
            {
                'id': 'smart_news_system',
                'name': '智能新闻系统',
                'modules': ['rss_news_processing', 'text_translation', 'notion_sync', 'feishu_integration'],
                'workflow': 'RSS 新闻 → AI 翻译 → Notion 存储 → 飞书通知',
                'description': '自动化新闻聚合、翻译、归档和分发',
                'use_case': '媒体、内容团队'
            },
            {
                'id': 'ai_content_pipeline',
                'name': 'AI 内容创作流水线',
                'modules': ['ai_chat', 'text_to_image', 'notion_sync', 'multi_channel_notification'],
                'workflow': 'AI 生成文本 → 生成配图 → Notion 归档 → 多渠道发布',
                'description': '全自动内容创作和发布',
                'use_case': '内容创作者、营销团队'
            },
            {
                'id': 'data_analysis_report',
                'name': '数据分析报告系统',
                'modules': ['data_etl', 'ai_chat', 'scheduled_report', 'email_automation'],
                'workflow': '数据采集 → AI 分析 → 生成报告 → 邮件发送',
                'description': '自动化数据分析和报告生成',
                'use_case': '数据分析师、管理层'
            },
            {
                'id': 'smart_customer_service',
                'name': '智能客服系统',
                'modules': ['rag_qa', 'feishu_integration', 'email_automation'],
                'workflow': 'RAG 问答 → 飞书通知人工 → 邮件跟进',
                'description': 'AI 客服 + 人工协作',
                'use_case': '客服团队'
            },
            {
                'id': 'video_creation_workflow',
                'name': '视频创作工作流',
                'modules': ['text_to_image', 'image_to_video', 'notion_sync', 'slack_integration'],
                'workflow': '文本 → 图片 → 视频 → 归档 → 通知',
                'description': '自动化视频创作流程',
                'use_case': '视频创作者、营销团队'
            },
            {
                'id': 'monitoring_system',
                'name': '全方位监控系统',
                'modules': ['monitoring_alert', 'multi_channel_notification', 'scheduled_report'],
                'workflow': '监控检查 → 异常告警 → 定期报告',
                'description': '系统监控和告警',
                'use_case': '运维团队、开发团队'
            },
            {
                'id': 'knowledge_management',
                'name': '知识管理系统',
                'modules': ['web_scraping', 'text_summarization', 'notion_sync', 'rag_qa'],
                'workflow': '内容采集 → AI 总结 → Notion 存储 → RAG 问答',
                'description': '自动化知识管理',
                'use_case': '研究团队、知识工作者'
            },
            {
                'id': 'social_media_automation',
                'name': '社交媒体自动化',
                'modules': ['ai_chat', 'text_to_image', 'scheduled_report', 'multi_channel_notification'],
                'workflow': 'AI 生成内容 → 生成配图 → 定时发布 → 多平台分发',
                'description': '社交媒体内容自动化',
                'use_case': '社交媒体运营'
            }
        ]
    
    def save_library(self, library, combinations):
        """保存模块库"""
        print("\n💾 保存模块库...")
        
        # 保存完整库
        library_file = f"{self.base_dir}/functional_modules/complete_library.json"
        os.makedirs(os.path.dirname(library_file), exist_ok=True)
        
        with open(library_file, 'w', encoding='utf-8') as f:
            json.dump(library, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 模块库已保存: {library['total_modules']} 个模块")
        
        # 保存组合方案
        combinations_file = f"{self.base_dir}/functional_modules/complete_combinations.json"
        
        with open(combinations_file, 'w', encoding='utf-8') as f:
            json.dump({
                'last_updated': __import__('time').strftime('%Y-%m-%d %H:%M:%S'),
                'total_combinations': len(combinations),
                'combinations': combinations
            }, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 组合方案已保存: {len(combinations)} 个")
        
        # 生成使用指南
        self.generate_usage_guide(library, combinations)
    
    def generate_usage_guide(self, library, combinations):
        """生成使用指南"""
        guide_file = f"{self.base_dir}/functional_modules/使用指南.md"
        
        guide_content = f"""# 功能模块库使用指南

## 📚 模块库概览

共 **{library['total_modules']} 个**功能模块，分为 **{len(library['categories'])} 大类**：

"""
        
        for cat_id, cat_info in library['categories'].items():
            guide_content += f"### {cat_info['name']}\n\n"
            guide_content += f"{cat_info['description']}\n\n"
            guide_content += f"包含 {len(cat_info['modules'])} 个模块：\n\n"
            
            for module_id in cat_info['modules'][:5]:  # 只显示前5个
                module = library['modules'][module_id]
                guide_content += f"- **{module['name']}**: {module['description']}\n"
            
            guide_content += "\n"
        
        guide_content += f"""## 🔗 组合方案

共 **{len(combinations)} 个**预定义组合方案：

"""
        
        for combo in combinations:
            guide_content += f"### {combo['name']}\n\n"
            guide_content += f"**工作流**: {combo['workflow']}\n\n"
            guide_content += f"**说明**: {combo['description']}\n\n"
            guide_content += f"**适用**: {combo['use_case']}\n\n"
            guide_content += f"**模块**: {', '.join(combo['modules'])}\n\n"
            guide_content += "---\n\n"
        
        with open(guide_file, 'w', encoding='utf-8') as f:
            f.write(guide_content)
        
        print(f"✅ 使用指南已生成")
    
    def run(self):
        """执行完整构建"""
        print("="*60)
        print("📚 完整功能模块库构建系统")
        print("="*60 + "\n")
        
        # 构建模块库
        library = self.build_complete_library()
        
        # 构建组合方案
        combinations = self.build_module_combinations()
        
        # 保存
        self.save_library(library, combinations)
        
        print("\n" + "="*60)
        print("✅ 完整模块库构建完成！")
        print("="*60)
        print(f"📊 统计:")
        for cat_id, cat_info in library['categories'].items():
            print(f"  {cat_info['name']}: {len(cat_info['modules'])} 个模块")
        print(f"  组合方案: {len(combinations)} 个")
        print("="*60 + "\n")


if __name__ == "__main__":
    builder = CompleteModuleLibrary()
    builder.run()

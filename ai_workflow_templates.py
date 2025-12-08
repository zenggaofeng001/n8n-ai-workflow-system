"""
n8n AI 助手 - 自媒体运营模板库
聚焦内容创作、新闻采集、自动化工作流
"""

from enum import Enum
from typing import Dict, List
from pydantic import BaseModel

class TemplateCategory(str, Enum):
    CONTENT = "content"         # 内容创作
    NEWS = "news"              # 新闻资讯
    AUTOMATION = "automation"  # 自动化
    SOCIAL = "social"          # 社交媒体
    VIDEO = "video"            # 视频制作

class WorkflowTemplate(BaseModel):
    id: str
    name: str
    name_cn: str
    description: str
    description_cn: str
    category: TemplateCategory
    icon: str
    detailed_prompt: str
    estimated_nodes: int
    difficulty: str
    tags: List[str]

# ==================== 自媒体运营8个核心模板 ====================

MEDIA_TEMPLATES = {
    "rag_content_assistant": WorkflowTemplate(
        id="rag_content_assistant",
        name="RAG Content Writing Assistant",
        name_cn="RAG智能写作助手",
        description="Use RAG to assist content creation with knowledge base",
        description_cn="使用RAG知识库辅助内容创作",
        category=TemplateCategory.CONTENT,
        icon="✍️",
        difficulty="medium",
        tags=["rag", "写作", "ai", "知识库"],
        estimated_nodes=25,
        detailed_prompt="""创建一个RAG驱动的智能写作助手工作流：

**应用场景：** 自媒体内容创作、文章写作、创意生成

**工作流架构：**

1. **知识库构建**
   
   **来源多样化：**
   - 飞书文档API（团队知识库）
   - Notion数据库（个人笔记）
   - 本地Markdown文件
   - 网页抓取（行业资讯）
   
   **文档处理：**
   - 支持格式：Markdown, PDF, DOCX
   - 智能分块：按段落或主题
   - 提取元数据：标题、标签、日期
   
   **向量化存储：**
   - 使用Pinecone向量数据库
   - Embedding模型：OpenAI text-embedding-3-small
   - 自动去重和更新

2. **写作辅助流程**
   
   **选题推荐：**
   - 输入关键词或主题
   - 从知识库检索相关内容
   - AI生成选题建议（5个方向）
   
   **大纲生成：**
   - 基于选定主题
   - 检索相关知识点
   - 生成结构化大纲（3-5个章节）
   
   **内容创作：**
   - 分段生成内容
   - 每段引用知识库来源
   - 自动添加引用链接
   
   **润色优化：**
   - 语言优化（口语化/专业化可选）
   - SEO关键词优化
   - 可读性检查

3. **多平台适配**
   
   **格式转换：**
   - 微信公众号格式
   - 知乎专栏格式
   - 小红书笔记格式
   - 今日头条格式
   
   **自动发布：**
   - 连接各平台API
   - 定时发布
   - 发布状态追踪

4. **数据分析**
   - 阅读量统计
   - 用户反馈收集
   - 热门话题识别

**所需凭证：**
- Pinecone API Key
- OpenAI API Key
- 飞书/Notion API（可选）
- 各平台发布API

**预期效果：**
- 写作效率提升3-5倍
- 内容质量稳定可控
- 自动化程度80%+
"""
    ),
    
    "news_aggregator": WorkflowTemplate(
        id="news_aggregator",
        name="AI News Aggregator & Publisher",
        name_cn="AI新闻聚合发布器",
        description="Auto-collect, summarize and publish news to multiple platforms",
        description_cn="自动采集、总结并发布新闻到多个平台",
        category=TemplateCategory.NEWS,
        icon="📰",
        difficulty="medium",
        tags=["新闻", "自动化", "聚合", "发布"],
        estimated_nodes=20,
        detailed_prompt="""创建一个智能新闻聚合和发布工作流：

**应用场景：** 新闻自媒体、行业资讯号、垂直领域内容

**工作流功能：**

1. **新闻源采集**
   
   **多源聚合：**
   - RSS订阅（TechCrunch, 36氪等）
   - API接口（NewsAPI, 微博热搜）
   - 网页爬取（特定网站）
   - 社交媒体（Twitter/X, Weibo）
   
   **智能筛选：**
   - 关键词过滤
   - 热度阈值
   - 时效性检查
   - 去重处理

2. **内容处理**
   
   **AI摘要生成：**
   - 每篇新闻生成100-200字摘要
   - 提取核心观点
   - 识别关键人物/事件
   - 生成吸引人的标题
   
   **分类打标：**
   - 自动分类（科技/财经/娱乐等）
   - 情感分析（正面/中性/负面）
   - 重要性评分（1-10分）
   
   **图片处理：**
   - 自动下载配图
   - 图片质量筛选
   - 批量压缩优化

3. **内容编排**
   
   **日报生成：**
   - 按分类整理
   - 添加"编辑推荐"
   - 生成封面图
   - HTML/Markdown格式
   
   **Newsletter制作：**
   - 精美排版
   - 响应式设计
   - 一句话快讯版块

4. **多平台发布**
   
   **目标平台：**
   - 飞书文档（团队共享）
   - Notion页面（知识库）
   - 微信公众号
   - 今日头条
   - 知乎专栏
   
   **发布策略：**
   - 定时发布（每天早8点）
   - 平台差异化内容
   - 自动添加话题标签

5. **数据追踪**
   - 发布记录
   - 阅读量统计
   - 热门内容分析

**所需凭证：**
- OpenAI API
- NewsAPI Key
- 各平台发布凭证

**预计输出：**
- 每日20-30条精选新闻
- 5-10篇深度解读
- 自动发布到5+平台
"""
    ),
    
    "feishu_notion_sync": WorkflowTemplate(
        id="feishu_notion_sync",
        name="Feishu ↔ Notion Sync Manager",
        name_cn="飞书Notion双向同步",
        description="Bi-directional sync between Feishu and Notion databases",
        description_cn="飞书和Notion数据库双向同步",
        category=TemplateCategory.AUTOMATION,
        icon="🔄",
        difficulty="hard",
        tags=["飞书", "notion", "同步", "协作"],
        estimated_nodes=30,
        detailed_prompt="""创建飞书和Notion双向同步工作流：

**应用场景：** 团队协作、知识管理、内容归档

**核心功能：**

1. **飞书 → Notion 同步**
   
   **监听飞书变化：**
   - Webhook监听文档更新
   - 定时轮询检查（每10分钟）
   - 支持文档类型：
     * 文档
     * 多维表格
     * 思维笔记
   
   **数据映射：**
   - 标题 → Notion标题
   - 内容 → Notion富文本
   - 标签 → Notion标签
   - 附件 → 下载后上传Notion
   
   **增量同步：**
   - 仅同步变化内容
   - 保持版本历史
   - 冲突检测和处理

2. **Notion → 飞书 同步**
   
   **监听Notion变化：**
   - Notion API 轮询
   - 监听数据库更新
   
   **内容转换：**
   - Notion Block → 飞书文档格式
   - 保留格式（标题、列表、代码块）
   - 图片自动上传
   
   **推送到飞书：**
   - 创建新文档
   - 更新已有文档
   - 通知相关人员

3. **智能功能**
   
   **自动分类：**
   - 根据内容自动添加标签
   - 智能归档到对应文件夹
   
   **摘要生成：**
   - 长文档自动生成摘要
   - 添加到文档开头
   
   **关键词提取：**
   - AI提取核心关键词
   - 自动打标签

4. **冲突处理**
   
   **检测机制：**
   - 时间戳对比
   - 内容diff检查
   
   **解决策略：**
   - 优先级设置（飞书优先/Notion优先）
   - 人工审核（发送通知）
   - 自动合并（智能合并）

5. **日志和监控**
   - 同步记录
   - 错误日志
   - 同步统计

**所需凭证：**
- 飞书应用凭证
- Notion Integration Token

**技术要点：**
- 使用队列处理避免限流
- 实现幂等性保证数据一致性
- 批量处理提升效率
"""
    ),
    
    "auto_video_clipper": WorkflowTemplate(
        id="auto_video_clipper",
        name="Auto Short Video Generator",
        name_cn="短视频自动剪辑器",
        description="AI-powered automatic video clipping for social media",
        description_cn="AI驱动的社交媒体短视频自动剪辑",
        category=TemplateCategory.VIDEO,
        icon="🎬",
        difficulty="hard",
        tags=["短视频", "剪辑", "ai", "自动化"],
        estimated_nodes=35,
        detailed_prompt="""创建AI驱动的短视频自动剪辑工作流：

**应用场景：** 抖音/快手/视频号短视频批量生产

**工作流架构：**

1. **素材获取**
   
   **视频来源：**
   - YouTube视频下载
   - Bilibili视频下载
   - 本地文件上传
   - 云存储（阿里云OSS）
   
   **音频提取：**
   - 提取音频轨道
   - 语音转文字（Whisper API）
   - 生成SRT字幕

2. **智能分析**
   
   **内容识别：**
   - 场景检测（OpenCV）
   - 人物识别
   - 文字识别（OCR）
   - 情感分析
   
   **高光时刻检测：**
   - 语音情绪波动点
   - 音量峰值
   - 画面变化点
   - 关键词匹配

3. **自动剪辑**
   
   **片段提取：**
   - 提取高光时刻（15-60秒）
   - 智能裁剪（保持完整句子）
   - 多个片段生成
   
   **格式适配：**
   - 竖屏转换（9:16）
   - 智能裁切（保留主体）
   - 添加黑边/模糊背景
   
   **字幕生成：**
   - 自动添加字幕
   - 字幕样式：
     * 抖音风格
     * B站风格
     * 自定义样式
   - 关键词高亮

4. **视觉增强**
   
   **特效添加：**
   - 开场动画
   - 转场效果
   - 结尾卡片（关注提醒）
   
   **背景音乐：**
   - 从音乐库随机选择
   - 音量自动调节
   - 与原音混音
   
   **文字叠加：**
   - 标题动画
   - 核心观点突出
   - 话题标签

5. **批量处理**
   
   **模板系统：**
   - 预设剪辑模板
   - 品牌水印
   - 统一片头片尾
   
   **批量生成：**
   - 一个长视频生成10+短视频
   - 并行处理
   - 进度追踪

6. **发布管理**
   
   **平台发布：**
   - 抖音开放平台API
   - 快手创作者平台
   - 视频号API
   
   **定时发布：**
   - 最佳发布时间智能推荐
   - 队列管理
   
   **数据分析：**
   - 播放量统计
   - 完播率分析
   - 优化建议

**所需工具：**
- FFmpeg（视频处理）
- OpenAI Whisper（语音识别）
- OpenCV（视觉处理）
- 剪映API或本地剪辑库

**技术栈：**
- Python + FFmpeg
- AI模型集成
- 云存储集成

**预计效果：**
- 1个60分钟视频 → 10-15个短视频
- 处理时间：5-10分钟
- 成功率：85%+
"""
    ),
    
    "content_calendar": WorkflowTemplate(
        id="content_calendar",
        name="AI Content Calendar Manager",
        name_cn="AI内容日历管理器",
        description="Plan, schedule and track content across platforms",
        description_cn="规划、排期和追踪跨平台内容发布",
        category=TemplateCategory.CONTENT,
        icon="📅",
        difficulty="medium",
        tags=["内容规划", "排期", "管理", "飞书"],
        estimated_nodes=22,
        detailed_prompt="""创建AI驱动的内容日历管理工作流：

**应用场景：** 自媒体团队、内容运营、多平台管理

**核心功能：**

1. **智能选题推荐**
   
   **数据源分析：**
   - 微博热搜
   - 知乎热榜
   - 百度指数
   - Google Trends
   
   **AI生成建议：**
   - 分析用户历史内容
   - 结合热点趋势
   - 每周生成30+选题
   - 按优先级排序

2. **内容日历**
   
   **存储方案：**
   - 飞书多维表格
   - Notion Database
   - Google Calendar
   
   **字段设计：**
   - 标题
   - 平台（多选）
   - 类型（图文/视频/直播）
   - 状态（草稿/审核/已发布）
   - 负责人
   - 截止日期
   - 发布时间
   
   **可视化：**
   - 月度日历视图
   - 甘特图
   - 看板视图

3. **协作工作流**
   
   **任务分配：**
   - 自动分配负责人
   - 发送飞书通知
   - 设置提醒（截止前1天）
   
   **审核流程：**
   - 创作完成→提交审核
   - 审核通过→排期发布
   - 审核不通过→返工

4. **自动发布**
   
   **定时发布：**
   - 从日历读取排期
   - 到时间自动发布
   - 支持平台：
     * 微信公众号
     * 知乎专栏
     * 小红书
     * 抖音/快手
   
   **发布确认：**
   - 发布成功→更新状态
   - 发布失败→通知重试

5. **数据分析**
   
   **效果追踪：**
   - 获取各平台数据
   - 阅读量/播放量
   - 点赞/评论/转发
   
   **AI分析：**
   - 最佳发布时间
   - 热门内容类型
   - 优化建议

6. **报表生成**
   - 周报/月报自动生成
   - 多维度数据对比
   - 导出Excel/PDF

**所需凭证：**
- 飞书/Notion API
- 各平台发布API
- 数据分析API

**预期效果：**
- 内容规划效率提升50%
- 发布准时率99%+
- 团队协作更顺畅
"""
    ),
    
    "social_listening": WorkflowTemplate(
        id="social_listening",
        name="Social Media Listening Tool",
        name_cn="社交媒体监听工具",
        description="Monitor brand mentions and trending topics",
        description_cn="监听品牌提及和热门话题",
        category=TemplateCategory.SOCIAL,
        icon="👂",
        difficulty="medium",
        tags=["监听", "舆情", "品牌", "数据分析"],
        estimated_nodes=25,
        detailed_prompt="""创建社交媒体监听和分析工作流：

**应用场景：** 品牌监控、舆情分析、竞品追踪

**监听范围：**

1. **平台覆盖**
   - 微博（关键词/话题）
   - 知乎（问题/回答）
   - 小红书（笔记）
   - 抖音/快手（评论）
   - B站（弹幕/评论）

2. **监听配置**
   
   **关键词设置：**
   - 品牌名称
   - 产品名称
   - 竞品名称
   - 行业关键词
   - 负面关键词
   
   **监听频率：**
   - 实时监听（Webhook）
   - 定时抓取（每30分钟）

3. **数据处理**
   
   **内容提取：**
   - 用户昵称
   - 发布内容
   - 互动数据（赞/评/转）
   - 发布时间
   - 平台来源
   
   **AI分析：**
   - 情感分析（正面/负面/中性）
   - 关键词提取
   - 话题分类
   - 影响力评分

4. **智能预警**
   
   **触发条件：**
   - 负面舆情（情感<-0.5）
   - 热点话题（讨论量>1000）
   - 竞品动态
   - KOL提及
   
   **通知方式：**
   - 飞书机器人@相关人
   - 企业微信消息
   - 邮件报警
   - 短信（紧急）

5. **数据存储**
   
   **数据库：**
   - Notion数据库（可视化）
   - Airtable（结构化）
   - MongoDB（大数据）
   
   **字段：**
   - 内容ID
   - 平台
   - 发布者
   - 内容摘要
   - 情感分值
   - 互动数据
   - 标签

6. **分析报告**
   
   **日报：**
   - 今日舆情概览
   - 热门话题TOP10
   - 负面舆情列表
   
   **周报：**
   - 趋势分析
   - 品牌声量变化
   - 竞品对比
   
   **可视化：**
   - 情感分布饼图
   - 声量趋势折线图
   - 热词云

**所需凭证：**
- 各平台API Key
- 飞书/企微Webhook

**预期价值：**
- 及时发现舆情风险
- 把握热点机会
- 了解用户真实反馈
"""
    ),
    
    "image_text_generator": WorkflowTemplate(
        id="image_text_generator",
        name="AI Image & Text Post Generator",
        name_cn="AI图文生成器",
        description="Generate engaging image-text posts with AI",
        description_cn="AI生成吸引人的图文内容",
        category=TemplateCategory.CONTENT,
        icon="🖼️",
        difficulty="medium",
        tags=["图文", "ai生成", "小红书", "设计"],
        estimated_nodes=18,
        detailed_prompt="""创建AI图文内容自动生成工作流：

**应用场景：** 小红书/微博图文、公众号配图、营销海报

**工作流程：**

1. **选题输入**
   - 输入主题关键词
   - 或从热点库随机选择

2. **文案生成**
   
   **AI撰写：**
   - 使用GPT-4生成文案
   - 风格可选：
     * 小红书风格（表情符号多）
     * 专业科普风
     * 情感故事风
     * 种草安利风
   
   **文案结构：**
   - 吸引眼球的标题
   - 3-5段正文
   - 行动号召（CTA）
   - 话题标签
   
   **优化：**
   - SEO关键词植入
   - 可读性检查
   - 表情符号添加

3. **配图生成**
   
   **AI绘图：**
   - 使用DALL-E 3或Midjourney
   - 根据文案主题生成
   - 支持风格：
     * 扁平插画
     * 3D渲染
     * 真实摄影
     * 手绘风格
   
   **图片处理：**
   - 自动裁剪为1:1或3:4
   - 添加文字叠加
   - Logo水印
   
   **备选方案：**
   - 从Unsplash搜索免费图
   - 从Pexels下载
   - 使用图库模板

4. **排版设计**
   
   **模板系统：**
   - 预设10+排版模板
   - 品牌色系
   - 字体规范
   
   **自动排版：**
   - 图片布局（单图/九宫格）
   - 文字叠加位置
   - 装饰元素添加

5. **批量生成**
   - 一次生成10组图文
   - 自动编号和归档
   - 批量下载

6. **发布集成**
   - 发布到小红书
   - 发布到微博
   - 保存到Notion

**所需凭证：**
- OpenAI API
- 图片生成API
- 平台发布凭证

**预期输出：**
- 10组完整图文素材/小时
- 质量稳定可控
- 平台适配完善
"""
    ),
    
    "influencer_outreach": WorkflowTemplate(
        id="influencer_outreach",
        name="Influencer Collaboration Manager",
        name_cn="达人合作管理器",
        description="Find, contact and track influencer collaborations",
        description_cn="寻找、联系和追踪达人合作",
        category=TemplateCategory.SOCIAL,
        icon="🤝",
        difficulty="medium",
        tags=["达人", "合作", "营销", "CRM"],
        estimated_nodes=20,
        detailed_prompt="""创建达人合作管理工作流：

**应用场景：** 品牌营销、达人投放、KOL管理

**核心功能：**

1. **达人发现**
   
   **数据源：**
   - 小红书达人
   - 抖音博主
   - B站UP主
   - 知乎大V
   
   **筛选条件：**
   - 粉丝数范围
   - 互动率>5%
   - 垂直领域匹配
   - 历史合作记录
   
   **AI分析：**
   - 内容质量评分
   - 粉丝画像分析
   - 报价合理性评估

2. **联系管理**
   
   **自动外联：**
   - 模板化私信/邮件
   - 个性化问候
   - 合作方案介绍
   
   **跟进提醒：**
   - 3天未回复自动跟进
   - 提醒人工介入
   
   **状态追踪：**
   - 已联系
   - 已回复
   - 谈判中
   - 已合作
   - 已拒绝

3. **合作管理**
   
   **信息记录：**
   - 达人资料
   - 报价信息
   - 合作内容
   - 发布时间
   - 合作金额
   
   **文件管理：**
   - 合同归档
   - 素材交接
   - 发布审核

4. **效果追踪**
   
   **数据抓取：**
   - 发布后数据监控
   - 播放量/阅读量
   - 互动数据
   - 转化追踪
   
   **ROI计算：**
   - 曝光成本
   - 转化成本
   - 性价比分析

5. **报表生成**
   - 合作总览
   - 效果对比
   - 优质达人名单
   - 下次合作建议

**数据存储：**
- Notion CRM
- 飞书多维表格

**所需凭证：**
- 各平台数据API

**预期价值：**
- 达人筛选效率提升70%
- 合作管理规范化
- 数据驱动决策
"""
    )
}

def get_template(template_id: str) -> WorkflowTemplate:
    """获取指定模板"""
    return MEDIA_TEMPLATES.get(template_id)

def get_all_templates() -> Dict[str, WorkflowTemplate]:
    """获取所有模板"""
    return MEDIA_TEMPLATES

def get_templates_by_category(category: TemplateCategory) -> List[WorkflowTemplate]:
    """按分类获取模板"""
    return [t for t in MEDIA_TEMPLATES.values() if t.category == category]

def search_templates(keyword: str) -> List[WorkflowTemplate]:
    """搜索模板"""
    keyword_lower = keyword.lower()
    results = []
    for template in MEDIA_TEMPLATES.values():
        if (keyword_lower in template.name.lower() or 
            keyword_lower in template.description.lower() or
            keyword_lower in template.name_cn or
            any(keyword_lower in tag for tag in template.tags)):
            results.append(template)
    return results

# 导出
__all__ = [
    'WorkflowTemplate',
    'TemplateCategory',
    'MEDIA_TEMPLATES',
    'get_template',
    'get_all_templates',
    'get_templates_by_category',
    'search_templates'
]

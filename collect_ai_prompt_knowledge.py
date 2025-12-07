"""
收集 AI 提示词和 MCP 的核心知识
从多个渠道获取最佳实践和技巧
"""

import requests
import json
import os
from typing import Dict, List
from datetime import datetime

class AIPromptKnowledgeCollector:
    def __init__(self):
        self.base_dir = "complete_knowledge_base/ai_core"
        os.makedirs(self.base_dir, exist_ok=True)
        
        # 知识来源
        self.sources = {
            'official_docs': 'https://docs.n8n.io',
            'community': 'https://community.n8n.io',
            'github': 'https://github.com/n8n-io/n8n'
        }
        
    def build_prompt_engineering_guide(self) -> Dict:
        """构建提示词工程指南"""
        print("📝 构建提示词工程指南...")
        
        guide = {
            'version': '1.0.0',
            'last_updated': datetime.now().isoformat(),
            'sections': {}
        }
        
        # 1. 基础原则
        guide['sections']['basic_principles'] = {
            'title': 'AI 提示词基础原则',
            'principles': [
                {
                    'name': '清晰明确',
                    'description': '提示词要清晰、具体、无歧义',
                    'example': {
                        'bad': '帮我写点东西',
                        'good': '写一篇 500 字的产品介绍，重点介绍功能和优势'
                    }
                },
                {
                    'name': '提供上下文',
                    'description': '给 AI 足够的背景信息',
                    'example': {
                        'bad': '翻译这段文字',
                        'good': '将以下技术文档从英文翻译成中文，保持专业术语准确性'
                    }
                },
                {
                    'name': '指定格式',
                    'description': '明确输出格式要求',
                    'example': {
                        'bad': '总结这篇文章',
                        'good': '用 3 个要点总结这篇文章，每个要点不超过 50 字'
                    }
                },
                {
                    'name': '角色设定',
                    'description': '让 AI 扮演特定角色',
                    'example': {
                        'prompt': '你是一位资深的技术文档编写专家，擅长将复杂技术概念用简单易懂的语言解释'
                    }
                },
                {
                    'name': '分步指导',
                    'description': '将复杂任务分解为步骤',
                    'example': {
                        'prompt': '''请按以下步骤分析数据：
1. 识别关键指标
2. 计算趋势
3. 发现异常
4. 提供建议'''
                    }
                }
            ]
        }
        
        # 2. n8n 特定技巧
        guide['sections']['n8n_specific'] = {
            'title': 'n8n AI 节点提示词技巧',
            'techniques': [
                {
                    'name': '使用表达式引用数据',
                    'description': '在提示词中引用前置节点的数据',
                    'example': {
                        'prompt': '分析以下数据：{{ $json.data }}',
                        'explanation': '使用 {{ }} 语法引用节点数据'
                    }
                },
                {
                    'name': '动态提示词',
                    'description': '根据输入动态构建提示词',
                    'example': {
                        'prompt': '''根据用户类型 {{ $json.userType }} 生成个性化回复：
- VIP 用户：提供详细的专属服务信息
- 普通用户：提供标准服务信息
- 新用户：提供欢迎和引导信息'''
                    }
                },
                {
                    'name': '结构化输出',
                    'description': '要求 AI 返回 JSON 格式',
                    'example': {
                        'prompt': '''分析以下文本并返回 JSON 格式：
{
  "sentiment": "positive/negative/neutral",
  "keywords": ["关键词1", "关键词2"],
  "summary": "摘要"
}'''
                    }
                },
                {
                    'name': '多语言处理',
                    'description': '处理多语言内容',
                    'example': {
                        'prompt': '''检测以下文本的语言，然后翻译成英文：
文本：{{ $json.text }}
输出格式：
{
  "detected_language": "语言代码",
  "original_text": "原文",
  "translated_text": "译文"
}'''
                    }
                }
            ]
        }
        
        # 3. 高级技巧
        guide['sections']['advanced_techniques'] = {
            'title': '高级提示词技巧',
            'techniques': [
                {
                    'name': 'Few-Shot Learning',
                    'description': '提供示例来引导 AI',
                    'example': {
                        'prompt': '''将产品名称转换为 URL slug：

示例：
输入：iPhone 15 Pro Max
输出：iphone-15-pro-max

输入：MacBook Air M2
输出：macbook-air-m2

现在处理：{{ $json.productName }}'''
                    }
                },
                {
                    'name': 'Chain of Thought',
                    'description': '让 AI 展示思考过程',
                    'example': {
                        'prompt': '''分析这个问题，请按以下步骤思考：
1. 理解问题的核心
2. 列出可能的解决方案
3. 评估每个方案的优缺点
4. 给出最佳建议

问题：{{ $json.question }}'''
                    }
                },
                {
                    'name': 'Self-Consistency',
                    'description': '多次生成并选择最佳结果',
                    'example': {
                        'prompt': '''生成 3 个不同版本的标题，然后选择最吸引人的一个：
内容：{{ $json.content }}
要求：标题要简洁、有吸引力、包含关键词'''
                    }
                },
                {
                    'name': 'Prompt Chaining',
                    'description': '将复杂任务分解为多个提示词',
                    'example': {
                        'step1': '第一步：提取文章的关键信息',
                        'step2': '第二步：基于关键信息生成摘要',
                        'step3': '第三步：将摘要翻译成多种语言'
                    }
                }
            ]
        }
        
        # 4. 常见场景模板
        guide['sections']['templates'] = {
            'title': '常见场景提示词模板',
            'templates': [
                {
                    'scenario': '内容总结',
                    'prompt': '''请总结以下内容：

内容：{{ $json.content }}

要求：
- 长度：不超过 200 字
- 格式：3-5 个要点
- 重点：突出关键信息和结论'''
                },
                {
                    'scenario': '情感分析',
                    'prompt': '''分析以下文本的情感倾向：

文本：{{ $json.text }}

请返回 JSON 格式：
{
  "sentiment": "positive/negative/neutral",
  "confidence": 0.0-1.0,
  "keywords": ["关键词"],
  "explanation": "简短解释"
}'''
                },
                {
                    'scenario': '数据提取',
                    'prompt': '''从以下文本中提取结构化信息：

文本：{{ $json.text }}

提取以下字段：
- 姓名
- 邮箱
- 电话
- 公司
- 职位

返回 JSON 格式'''
                },
                {
                    'scenario': '内容生成',
                    'prompt': '''根据以下信息生成产品描述：

产品名称：{{ $json.name }}
特点：{{ $json.features }}
目标用户：{{ $json.audience }}

要求：
- 长度：300-500 字
- 风格：专业但易懂
- 包含：功能介绍、使用场景、优势'''
                },
                {
                    'scenario': '代码生成',
                    'prompt': '''生成 JavaScript 代码来实现以下功能：

需求：{{ $json.requirement }}

要求：
- 使用现代 ES6+ 语法
- 添加注释说明
- 包含错误处理
- 返回可直接运行的代码'''
                },
                {
                    'scenario': '翻译',
                    'prompt': '''将以下文本翻译成 {{ $json.targetLanguage }}：

原文：{{ $json.text }}

要求：
- 保持原意
- 符合目标语言习惯
- 保留专业术语
- 如有不确定的地方，提供多个选项'''
                }
            ]
        }
        
        print(f"✅ 提示词指南已构建")
        return guide
    
    def build_mcp_knowledge_base(self) -> Dict:
        """构建 MCP 知识库"""
        print("\n🔌 构建 MCP 知识库...")
        
        knowledge = {
            'version': '1.0.0',
            'last_updated': datetime.now().isoformat(),
            'sections': {}
        }
        
        # 1. MCP 基础概念
        knowledge['sections']['basics'] = {
            'title': 'MCP (Model Context Protocol) 基础',
            'concepts': [
                {
                    'name': '什么是 MCP',
                    'description': 'Model Context Protocol 是一个标准化协议，让 AI 模型能够安全地访问外部工具和数据源',
                    'benefits': [
                        '统一的工具调用接口',
                        '安全的权限控制',
                        '可扩展的工具生态',
                        '跨平台兼容'
                    ]
                },
                {
                    'name': 'MCP 在 n8n 中的作用',
                    'description': 'n8n 通过 MCP 让 AI Agent 能够调用各种工具和服务',
                    'use_cases': [
                        '让 AI 访问数据库',
                        '让 AI 调用 API',
                        '让 AI 操作文件',
                        '让 AI 执行自定义代码'
                    ]
                }
            ]
        }
        
        # 2. MCP 工具类型
        knowledge['sections']['tool_types'] = {
            'title': 'MCP 工具类型',
            'types': [
                {
                    'name': 'HTTP Request Tool',
                    'description': '让 AI 调用 HTTP API',
                    'example': {
                        'tool_name': 'fetch_weather',
                        'description': '获取指定城市的天气信息',
                        'parameters': {
                            'city': '城市名称',
                            'units': '温度单位 (celsius/fahrenheit)'
                        },
                        'usage': 'AI 可以说："获取北京的天气"，系统会自动调用这个工具'
                    }
                },
                {
                    'name': 'Database Tool',
                    'description': '让 AI 查询数据库',
                    'example': {
                        'tool_name': 'query_customers',
                        'description': '查询客户信息',
                        'parameters': {
                            'query': 'SQL 查询条件',
                            'limit': '返回数量限制'
                        },
                        'usage': 'AI 可以说："查找最近注册的 10 个客户"'
                    }
                },
                {
                    'name': 'Code Execution Tool',
                    'description': '让 AI 执行代码',
                    'example': {
                        'tool_name': 'calculate',
                        'description': '执行数学计算',
                        'parameters': {
                            'expression': '数学表达式'
                        },
                        'usage': 'AI 可以说："计算 (123 + 456) * 789"'
                    }
                },
                {
                    'name': 'File Operation Tool',
                    'description': '让 AI 操作文件',
                    'example': {
                        'tool_name': 'read_file',
                        'description': '读取文件内容',
                        'parameters': {
                            'path': '文件路径',
                            'encoding': '编码格式'
                        },
                        'usage': 'AI 可以说："读取 data.json 文件"'
                    }
                }
            ]
        }
        
        # 3. MCP 最佳实践
        knowledge['sections']['best_practices'] = {
            'title': 'MCP 使用最佳实践',
            'practices': [
                {
                    'name': '清晰的工具描述',
                    'description': '工具描述要让 AI 能够理解何时使用',
                    'example': {
                        'bad': '获取数据',
                        'good': '从数据库查询客户信息，支持按姓名、邮箱、注册时间筛选'
                    }
                },
                {
                    'name': '合理的参数设计',
                    'description': '参数要清晰、必要、有默认值',
                    'example': {
                        'tool': 'search_products',
                        'parameters': {
                            'keyword': {
                                'type': 'string',
                                'required': True,
                                'description': '搜索关键词'
                            },
                            'category': {
                                'type': 'string',
                                'required': False,
                                'default': 'all',
                                'description': '产品分类'
                            },
                            'limit': {
                                'type': 'number',
                                'required': False,
                                'default': 10,
                                'description': '返回数量'
                            }
                        }
                    }
                },
                {
                    'name': '错误处理',
                    'description': '工具要有完善的错误处理',
                    'example': {
                        'code': '''try {
    const result = await fetchData(params);
    return { success: true, data: result };
} catch (error) {
    return { 
        success: false, 
        error: error.message,
        suggestion: "请检查参数是否正确"
    };
}'''
                    }
                },
                {
                    'name': '权限控制',
                    'description': '限制工具的访问权限',
                    'example': {
                        'permissions': [
                            '只读数据库访问',
                            '限制文件路径',
                            'API 调用频率限制',
                            '敏感操作需要确认'
                        ]
                    }
                }
            ]
        }
        
        # 4. 实战案例
        knowledge['sections']['case_studies'] = {
            'title': 'MCP 实战案例',
            'cases': [
                {
                    'name': '智能客服系统',
                    'description': 'AI 客服可以查询订单、更新状态、发送通知',
                    'tools': [
                        {
                            'name': 'query_order',
                            'description': '查询订单信息'
                        },
                        {
                            'name': 'update_order_status',
                            'description': '更新订单状态'
                        },
                        {
                            'name': 'send_notification',
                            'description': '发送通知给客户'
                        }
                    ],
                    'workflow': '''
1. 用户问："我的订单 #12345 状态如何？"
2. AI 调用 query_order(order_id="12345")
3. AI 回复："您的订单已发货，预计明天送达"
4. 如果用户要求更新，AI 调用 update_order_status()
5. AI 调用 send_notification() 通知用户
'''
                },
                {
                    'name': '数据分析助手',
                    'description': 'AI 可以查询数据、生成图表、导出报告',
                    'tools': [
                        {
                            'name': 'query_database',
                            'description': '执行 SQL 查询'
                        },
                        {
                            'name': 'generate_chart',
                            'description': '生成数据图表'
                        },
                        {
                            'name': 'export_report',
                            'description': '导出 Excel 报告'
                        }
                    ],
                    'workflow': '''
1. 用户问："显示本月销售趋势"
2. AI 调用 query_database(query="SELECT date, SUM(amount) FROM sales WHERE month=current_month GROUP BY date")
3. AI 调用 generate_chart(type="line", data=results)
4. AI 展示图表并分析趋势
5. 用户要求导出，AI 调用 export_report()
'''
                },
                {
                    'name': '内容管理系统',
                    'description': 'AI 可以创建、编辑、发布内容',
                    'tools': [
                        {
                            'name': 'create_article',
                            'description': '创建文章'
                        },
                        {
                            'name': 'upload_image',
                            'description': '上传图片'
                        },
                        {
                            'name': 'publish_content',
                            'description': '发布内容'
                        }
                    ],
                    'workflow': '''
1. 用户说："创建一篇关于 AI 的文章"
2. AI 生成文章内容
3. AI 调用 create_article(title="...", content="...")
4. 用户要求添加配图
5. AI 调用 upload_image() 上传图片
6. AI 调用 publish_content() 发布
'''
                }
            ]
        }
        
        print(f"✅ MCP 知识库已构建")
        return knowledge

    
    def build_practical_examples(self) -> Dict:
        """构建实战示例库"""
        print("\n💡 构建实战示例库...")
        
        examples = {
            'version': '1.0.0',
            'last_updated': datetime.now().isoformat(),
            'categories': {}
        }
        
        # 1. 提示词实战示例
        examples['categories']['prompt_examples'] = {
            'title': '提示词实战示例',
            'examples': [
                {
                    'name': 'RAG 问答系统提示词',
                    'scenario': '基于知识库的智能问答',
                    'prompt': '''你是一个专业的知识库助手。

上下文信息：
{{ $json.context }}

用户问题：
{{ $json.question }}

请基于上下文信息回答问题：
1. 如果上下文中有相关信息，直接回答
2. 如果信息不完整，说明需要补充什么
3. 如果完全没有相关信息，诚实地说不知道
4. 回答要准确、简洁、专业
5. 如果可能，引用具体的来源''',
                    'tips': [
                        '明确角色定位',
                        '提供上下文',
                        '设定回答规则',
                        '要求引用来源'
                    ]
                },
                {
                    'name': '多步骤任务提示词',
                    'scenario': '复杂任务分解执行',
                    'prompt': '''任务：分析用户反馈并生成改进建议

步骤 1：情感分析
- 分析反馈的整体情感倾向
- 识别正面和负面评价

步骤 2：主题提取
- 提取反馈中提到的主要问题
- 按重要性排序

步骤 3：生成建议
- 针对每个问题提供具体改进建议
- 评估实施难度和优先级

步骤 4：输出报告
- 生成结构化的分析报告
- 包含数据支持和行动计划

用户反馈：
{{ $json.feedback }}''',
                    'tips': [
                        '清晰的步骤划分',
                        '每步有明确目标',
                        '逻辑连贯',
                        '结构化输出'
                    ]
                },
                {
                    'name': '动态角色提示词',
                    'scenario': '根据场景切换角色',
                    'prompt': '''根据用户类型调整回复风格：

{% if $json.userType === "technical" %}
你是一位技术专家，使用专业术语，提供详细的技术细节。
{% elif $json.userType === "business" %}
你是一位商业顾问，关注商业价值和 ROI，使用商业语言。
{% else %}
你是一位友好的客服，使用简单易懂的语言，耐心解答。
{% endif %}

用户问题：{{ $json.question }}

请根据用户类型提供合适的回答。''',
                    'tips': [
                        '使用条件逻辑',
                        '角色差异化',
                        '语言风格适配',
                        '内容深度调整'
                    ]
                }
            ]
        }
        
        # 2. MCP 工具实战示例
        examples['categories']['mcp_examples'] = {
            'title': 'MCP 工具实战示例',
            'examples': [
                {
                    'name': '数据库查询工具',
                    'description': '让 AI 能够查询数据库',
                    'tool_definition': {
                        'name': 'query_database',
                        'description': '查询数据库并返回结果。支持 SELECT 查询，自动处理分页和格式化。',
                        'parameters': {
                            'table': {
                                'type': 'string',
                                'description': '表名',
                                'required': True
                            },
                            'conditions': {
                                'type': 'object',
                                'description': '查询条件，如 {"status": "active", "created_at": ">2024-01-01"}',
                                'required': False
                            },
                            'limit': {
                                'type': 'number',
                                'description': '返回数量限制',
                                'default': 10
                            }
                        }
                    },
                    'implementation': '''
// n8n Code 节点实现
const { table, conditions = {}, limit = 10 } = $input.params;

// 构建 SQL 查询
let query = `SELECT * FROM ${table}`;
const values = [];

if (Object.keys(conditions).length > 0) {
    const whereClauses = [];
    for (const [key, value] of Object.entries(conditions)) {
        if (typeof value === 'string' && value.startsWith('>')) {
            whereClauses.push(`${key} > ?`);
            values.push(value.substring(1));
        } else {
            whereClauses.push(`${key} = ?`);
            values.push(value);
        }
    }
    query += ` WHERE ${whereClauses.join(' AND ')}`;
}

query += ` LIMIT ${limit}`;

// 执行查询
const results = await $('PostgreSQL').execute(query, values);

return {
    success: true,
    data: results,
    count: results.length
};
''',
                    'usage_example': '''
用户："查找最近注册的 5 个用户"
AI 调用：query_database({
    table: "users",
    conditions: {"created_at": ">2024-12-01"},
    limit: 5
})
AI 回复："找到 5 个最近注册的用户：[列出用户信息]"
'''
                },
                {
                    'name': 'API 调用工具',
                    'description': '让 AI 调用外部 API',
                    'tool_definition': {
                        'name': 'call_api',
                        'description': '调用外部 API 获取数据',
                        'parameters': {
                            'endpoint': {
                                'type': 'string',
                                'description': 'API 端点',
                                'required': True
                            },
                            'method': {
                                'type': 'string',
                                'description': 'HTTP 方法',
                                'enum': ['GET', 'POST', 'PUT', 'DELETE'],
                                'default': 'GET'
                            },
                            'params': {
                                'type': 'object',
                                'description': '请求参数',
                                'required': False
                            }
                        }
                    },
                    'implementation': '''
const { endpoint, method = 'GET', params = {} } = $input.params;

const response = await $http.request({
    method: method,
    url: endpoint,
    [method === 'GET' ? 'params' : 'data']: params,
    headers: {
        'Authorization': `Bearer ${$env.API_KEY}`
    }
});

return {
    success: true,
    data: response.data,
    status: response.status
};
''',
                    'usage_example': '''
用户："获取今天的天气"
AI 调用：call_api({
    endpoint: "https://api.weather.com/v1/current",
    method: "GET",
    params: {"city": "Beijing", "units": "metric"}
})
AI 回复："北京今天晴，温度 15°C"
'''
                },
                {
                    'name': '文件操作工具',
                    'description': '让 AI 读写文件',
                    'tool_definition': {
                        'name': 'file_operations',
                        'description': '读取、写入、列出文件',
                        'parameters': {
                            'operation': {
                                'type': 'string',
                                'enum': ['read', 'write', 'list'],
                                'required': True
                            },
                            'path': {
                                'type': 'string',
                                'description': '文件路径',
                                'required': True
                            },
                            'content': {
                                'type': 'string',
                                'description': '写入内容（仅 write 操作）',
                                'required': False
                            }
                        }
                    },
                    'implementation': '''
const { operation, path, content } = $input.params;

switch (operation) {
    case 'read':
        const data = await $('Read Binary File').execute({ filePath: path });
        return { success: true, content: data.toString() };
    
    case 'write':
        await $('Write Binary File').execute({ 
            fileName: path, 
            data: content 
        });
        return { success: true, message: 'File written' };
    
    case 'list':
        const files = await $('Execute Command').execute({ 
            command: `ls ${path}` 
        });
        return { success: true, files: files.split('\\n') };
}
''',
                    'usage_example': '''
用户："读取 config.json 文件"
AI 调用：file_operations({
    operation: "read",
    path: "/data/config.json"
})
AI 回复："配置文件内容：[显示内容]"
'''
                }
            ]
        }
        
        # 3. 组合使用示例
        examples['categories']['combined_examples'] = {
            'title': '提示词 + MCP 组合使用',
            'examples': [
                {
                    'name': '智能数据分析',
                    'description': 'AI 查询数据、分析趋势、生成报告',
                    'system_prompt': '''你是一位数据分析专家。

可用工具：
1. query_database - 查询数据库
2. generate_chart - 生成图表
3. export_report - 导出报告

工作流程：
1. 理解用户的分析需求
2. 使用 query_database 获取数据
3. 分析数据并发现洞察
4. 使用 generate_chart 可视化
5. 生成分析报告

请主动使用工具来完成分析任务。''',
                    'user_query': '分析本月销售趋势',
                    'ai_workflow': '''
1. AI 调用 query_database({
    table: "sales",
    conditions: {"date": ">2024-12-01"}
})

2. AI 分析数据：
   - 总销售额：¥1,234,567
   - 日均销售：¥41,152
   - 增长率：+15%

3. AI 调用 generate_chart({
    type: "line",
    data: daily_sales,
    title: "12月销售趋势"
})

4. AI 生成报告并回复用户
'''
                },
                {
                    'name': '智能内容创作',
                    'description': 'AI 生成内容、配图、发布',
                    'system_prompt': '''你是一位内容创作助手。

可用工具：
1. generate_image - 生成图片
2. create_article - 创建文章
3. publish_content - 发布内容

创作流程：
1. 理解内容主题和要求
2. 生成高质量文章内容
3. 使用 generate_image 创建配图
4. 使用 create_article 保存文章
5. 确认后使用 publish_content 发布

注意保持内容质量和一致性。''',
                    'user_query': '写一篇关于 AI 的文章',
                    'ai_workflow': '''
1. AI 生成文章内容（标题、正文、摘要）

2. AI 调用 generate_image({
    prompt: "futuristic AI technology illustration",
    style: "professional"
})

3. AI 调用 create_article({
    title: "AI 技术的未来展望",
    content: "...",
    image_url: "..."
})

4. AI 询问："文章已创建，是否发布？"

5. 用户确认后，AI 调用 publish_content()
'''
                }
            ]
        }
        
        print(f"✅ 实战示例库已构建")
        return examples
    
    def build_tips_and_tricks(self) -> Dict:
        """构建技巧和窍门"""
        print("\n🎯 构建技巧和窍门...")
        
        tips = {
            'version': '1.0.0',
            'last_updated': datetime.now().isoformat(),
            'categories': {}
        }
        
        # 提示词技巧
        tips['categories']['prompt_tips'] = {
            'title': '提示词优化技巧',
            'tips': [
                {
                    'tip': '使用具体的数字和指标',
                    'bad': '写一篇短文',
                    'good': '写一篇 500 字的文章，包含 3 个要点'
                },
                {
                    'tip': '提供输出格式示例',
                    'bad': '提取信息',
                    'good': '提取信息并按以下格式输出：\n姓名：\n邮箱：\n电话：'
                },
                {
                    'tip': '使用分隔符区分不同部分',
                    'example': '''###指令###
总结以下文本

###文本###
{{ $json.text }}

###要求###
- 不超过 100 字
- 突出关键点'''
                },
                {
                    'tip': '让 AI 先思考再回答',
                    'example': '在回答之前，请先分析问题的关键点，然后给出答案'
                },
                {
                    'tip': '使用约束条件',
                    'example': '''生成产品描述，必须：
- 包含 3 个核心功能
- 不超过 200 字
- 使用专业但易懂的语言
- 避免使用夸张词汇'''
                }
            ]
        }
        
        # MCP 技巧
        tips['categories']['mcp_tips'] = {
            'title': 'MCP 使用技巧',
            'tips': [
                {
                    'tip': '工具描述要详细',
                    'bad': '查询数据',
                    'good': '从 PostgreSQL 数据库查询数据，支持条件筛选、排序和分页。返回 JSON 格式的结果数组。'
                },
                {
                    'tip': '参数要有清晰的类型和说明',
                    'example': {
                        'parameter': 'date_range',
                        'type': 'object',
                        'description': '日期范围，格式：{"start": "2024-01-01", "end": "2024-12-31"}',
                        'required': False,
                        'default': '最近 30 天'
                    }
                },
                {
                    'tip': '提供工具使用示例',
                    'example': '''工具：search_products
示例调用：
{
    "keyword": "laptop",
    "category": "electronics",
    "price_range": {"min": 500, "max": 2000},
    "sort": "price_asc"
}'''
                },
                {
                    'tip': '实现幂等性',
                    'description': '相同的输入应该产生相同的输出，避免副作用'
                },
                {
                    'tip': '添加日志和监控',
                    'example': '''
console.log(`Tool called: ${toolName}`);
console.log(`Parameters: ${JSON.stringify(params)}`);
console.log(`Result: ${JSON.stringify(result)}`);
'''
                }
            ]
        }
        
        print(f"✅ 技巧和窍门已构建")
        return tips
    
    def save_all_knowledge(self, prompt_guide, mcp_knowledge, examples, tips):
        """保存所有知识"""
        print("\n💾 保存知识库...")
        
        # 保存提示词指南
        with open(f"{self.base_dir}/prompt_engineering_guide.json", 'w', encoding='utf-8') as f:
            json.dump(prompt_guide, f, indent=2, ensure_ascii=False)
        print(f"✅ 提示词指南已保存")
        
        # 保存 MCP 知识库
        with open(f"{self.base_dir}/mcp_knowledge_base.json", 'w', encoding='utf-8') as f:
            json.dump(mcp_knowledge, f, indent=2, ensure_ascii=False)
        print(f"✅ MCP 知识库已保存")
        
        # 保存实战示例
        with open(f"{self.base_dir}/practical_examples.json", 'w', encoding='utf-8') as f:
            json.dump(examples, f, indent=2, ensure_ascii=False)
        print(f"✅ 实战示例已保存")
        
        # 保存技巧窍门
        with open(f"{self.base_dir}/tips_and_tricks.json", 'w', encoding='utf-8') as f:
            json.dump(tips, f, indent=2, ensure_ascii=False)
        print(f"✅ 技巧窍门已保存")
        
        # 生成 Markdown 文档
        self.generate_markdown_docs(prompt_guide, mcp_knowledge, examples, tips)
    
    def generate_markdown_docs(self, prompt_guide, mcp_knowledge, examples, tips):
        """生成 Markdown 文档"""
        print("\n📄 生成 Markdown 文档...")
        
        # 生成总览文档
        principles_count = len(prompt_guide['sections']['basic_principles']['principles'])
        tool_types_count = len(mcp_knowledge['sections']['tool_types']['types'])
        examples_count = sum(len(cat['examples']) for cat in examples['categories'].values())
        tips_count = sum(len(cat['tips']) for cat in tips['categories'].values())
        
        overview = f"""# AI 提示词和 MCP 核心知识库

## 📚 知识库概览

本知识库包含 n8n AI 功能的核心知识：

### 1. 提示词工程指南
- 基础原则
- n8n 特定技巧
- 高级技巧
- 常见场景模板

### 2. MCP 知识库
- MCP 基础概念
- 工具类型
- 最佳实践
- 实战案例

### 3. 实战示例
- 提示词实战示例
- MCP 工具实战示例
- 组合使用示例

### 4. 技巧和窍门
- 提示词优化技巧
- MCP 使用技巧

## 📊 知识库统计

- 提示词原则: {principles_count}
- MCP 工具类型: {tool_types_count}
- 实战示例: {examples_count}
- 技巧窍门: {tips_count}

---

**版本**: 1.0.0  
**最后更新**: {datetime.now().strftime('%Y-%m-%d')}
"""
        
        with open(f"{self.base_dir}/README.md", 'w', encoding='utf-8') as f:
            f.write(overview)
        
        print(f"✅ Markdown 文档已生成")
    
    def run(self):
        """执行完整收集"""
        print("="*60)
        print("🧠 AI 提示词和 MCP 核心知识收集系统")
        print("="*60 + "\n")
        
        # 构建各部分
        prompt_guide = self.build_prompt_engineering_guide()
        mcp_knowledge = self.build_mcp_knowledge_base()
        examples = self.build_practical_examples()
        tips = self.build_tips_and_tricks()
        
        # 保存
        self.save_all_knowledge(prompt_guide, mcp_knowledge, examples, tips)
        
        print("\n" + "="*60)
        print("✅ 知识收集完成！")
        print("="*60)
        print(f"📊 统计:")
        print(f"  - 提示词原则: {len(prompt_guide['sections']['basic_principles']['principles'])}")
        print(f"  - MCP 工具类型: {len(mcp_knowledge['sections']['tool_types']['types'])}")
        print(f"  - 实战示例: {sum(len(cat['examples']) for cat in examples['categories'].values())}")
        print(f"  - 技巧窍门: {sum(len(cat['tips']) for cat in tips['categories'].values())}")
        print("="*60 + "\n")


if __name__ == "__main__":
    collector = AIPromptKnowledgeCollector()
    collector.run()

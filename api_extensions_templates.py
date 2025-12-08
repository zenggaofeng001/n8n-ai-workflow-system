"""
模板管理API扩展
为 n8n_ai_backend.py 添加的API端点
"""

# 添加到 n8n_ai_backend.py 文件末尾的代码

# ==================== 模板管理API ====================

from ai_workflow_templates import (
    get_template,
    get_all_templates,
    get_templates_by_category,
    search_templates,
    TemplateCategory
)

@app.get("/api/templates")
async def list_templates():
    """获取所有预设模板"""
    try:
        templates = get_all_templates()
        template_list = []
        for template_id, template in templates.items():
            template_list.append({
                "id": template.id,
                "name": template.name,
                "name_cn": template.name_cn,
                "description": template.description,
                "description_cn": template.description_cn,
                "category": template.category,
                "icon": template.icon,
                "difficulty": template.difficulty,
                "tags": template.tags,
                "estimated_nodes": template.estimated_nodes
            })
        
        logger.info(f"返回 {len(template_list)} 个模板")
        return {
            "success": True,
            "templates": template_list,
            "count": len(template_list)
        }
    except Exception as e:
        logger.error(f"获取模板列表失败: {e}")
        return {"success": False, "error": str(e)}, 500

@app.get("/api/templates/{template_id}")
async def get_template_detail(template_id: str):
    """获取模板详情（包含详细提示词）"""
    try:
        template = get_template(template_id)
        if not template:
            return {"success": False, "error": f"模板 {template_id} 不存在"}, 404
        
        return {
            "success": True,
            "template": {
                "id": template.id,
                "name": template.name,
                "name_cn": template.name_cn,
                "description": template.description,
                "description_cn": template.description_cn,
                "category": template.category,
                "icon": template.icon,
                "difficulty": template.difficulty,
                "tags": template.tags,
                "detailed_prompt": template.detailed_prompt,
                "estimated_nodes": template.estimated_nodes
            }
        }
    except Exception as e:
        logger.error(f"获取模板详情失败: {e}")
        return {"success": False, "error": str(e)}, 500

@app.post("/api/templates/{template_id}/apply")
async def apply_template(template_id: str):
    """应用模板，生成工作流"""
    try:
        template = get_template(template_id)
        if not template:
            return {"success": False, "error": f"模板 {template_id} 不存在"}, 404
        
        logger.info(f"应用模板: {template.name}")
        
        # 使用模板的详细提示词生成工作流
        request = WorkflowRequest(prompt=template.detailed_prompt)
        result = await generate_workflow(request)
        
        # 添加模板信息
        if result.workflow:
            result.workflow['template_id'] = template_id
            result.workflow['template_name'] = template.name
        
        return result
    except Exception as e:
        logger.error(f"应用模板失败: {e}")
        return {"success": False, "error": str(e)}, 500

@app.get("/api/templates/category/{category}")
async def get_templates_by_cat(category: str):
    """按分类获取模板"""
    try:
        cat_enum = TemplateCategory(category)
        templates = get_templates_by_category(cat_enum)
        
        template_list = []
        for template in templates:
            template_list.append({
                "id": template.id,
                "name": template.name,
                "name_cn": template.name_cn,
                "description_cn": template.description_cn,
                "icon": template.icon,
                "difficulty": template.difficulty
            })
        
        return {
            "success": True,
            "category": category,
            "templates": template_list,
            "count": len(template_list)
        }
    except ValueError:
        return {"success": False, "error": f"无效的分类: {category}"}, 400
    except Exception as e:
        logger.error(f"获取分类模板失败: {e}")
        return {"success": False, "error": str(e)}, 500

@app.get("/api/templates/search")
async def search_templates_api(keyword: str):
    """搜索模板"""
    try:
        templates = search_templates(keyword)
        
        template_list = []
        for template in templates:
            template_list.append({
                "id": template.id,
                "name": template.name,
                "name_cn": template.name_cn,
                "description_cn": template.description_cn,
                "icon": template.icon,
                "tags": template.tags
            })
        
        return {
            "success": True,
            "keyword": keyword,
            "templates": template_list,
            "count": len(template_list)
        }
    except Exception as e:
        logger.error(f"搜索模板失败: {e}")
        return {"success": False, "error": str(e)}, 500

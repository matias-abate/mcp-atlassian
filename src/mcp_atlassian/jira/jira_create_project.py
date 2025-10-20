"""
Nueva función para crear proyectos en Jira
Debe agregarse al MCP Atlassian
"""

async def jira_create_project(
    key: str,
    name: str,
    project_type_key: str = "software",  # software, service_desk, business
    template_key: str = "com.pyxis.greenhopper.jira:gh-simplified-scrum",
    lead_account_id: str = None,
    description: str = "",
    assignee_type: str = "PROJECT_LEAD",  # PROJECT_LEAD o UNASSIGNED
    avatar_id: int = None,
    category_id: int = None
) -> dict:
    """
    Crea un nuevo proyecto en Jira
    
    Args:
        key: Clave del proyecto (ej: "PROJ")
        name: Nombre del proyecto
        project_type_key: Tipo de proyecto (software, service_desk, business)
        template_key: Template a usar
        lead_account_id: ID del líder del proyecto
        description: Descripción del proyecto
        assignee_type: Tipo de asignación por defecto
        avatar_id: ID del avatar del proyecto
        category_id: ID de categoría del proyecto
        
    Returns:
        dict: Información del proyecto creado
        
    Endpoint: POST /rest/api/3/project (Cloud)
    Endpoint: POST /rest/api/2/project (Server/DC)
    """
    
    payload = {
        "key": key,
        "name": name,
        "projectTypeKey": project_type_key,
        "projectTemplateKey": template_key,
        "description": description,
        "assigneeType": assignee_type
    }
    
    if lead_account_id:
        payload["leadAccountId"] = lead_account_id
    
    if avatar_id:
        payload["avatarId"] = avatar_id
        
    if category_id:
        payload["categoryId"] = category_id
    
    # Implementación depende de si es Cloud o Server
    # Cloud: POST https://your-domain.atlassian.net/rest/api/3/project
    # Server: POST https://your-domain.com/rest/api/2/project
    
    # Pseudo-código del request:
    # response = await jira_client.post(
    #     f"{jira_url}/rest/api/3/project",  # o /2/ para Server
    #     json=payload
    # )
    # return response.json()
    
    return {
        "id": "10000",
        "key": key,
        "self": f"https://your-domain.atlassian.net/rest/api/3/project/{key}",
        "name": name
    }


# Templates comunes para projectTemplateKey:
JIRA_PROJECT_TEMPLATES = {
    # Scrum
    "scrum": "com.pyxis.greenhopper.jira:gh-simplified-scrum",
    "scrum_classic": "com.pyxis.greenhopper.jira:gh-scrum-template",
    
    # Kanban
    "kanban": "com.pyxis.greenhopper.jira:gh-simplified-kanban",
    "kanban_classic": "com.pyxis.greenhopper.jira:gh-kanban-template",
    
    # Basic
    "basic": "com.atlassian.jira-core-project-templates:jira-core-simplified-process-control",
    
    # Service Desk
    "service_desk": "com.atlassian.servicedesk:simplified-it-service-management",
}
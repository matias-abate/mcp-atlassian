"""
Nueva función para obtener opciones de campos desplegables
Debe agregarse al MCP Atlassian
"""

async def jira_get_field_options(
    field_key: str,
    project_key: str = None,
    issue_type_id: str = None,
    start_at: int = 0,
    max_results: int = 50
) -> dict:
    """
    Obtiene las opciones disponibles para campos desplegables (select, multiselect)
    
    Args:
        field_key: ID del campo (ej: "customfield_10001" o "priority")
        project_key: Clave del proyecto (opcional, para filtrar opciones)
        issue_type_id: ID del tipo de issue (opcional)
        start_at: Índice de inicio para paginación
        max_results: Máximo de resultados
        
    Returns:
        dict: Lista de opciones disponibles con sus valores e IDs
        
    Endpoint Cloud: GET /rest/api/3/field/{fieldKey}/option
    Endpoint Server: Depende del tipo de campo
    """
    
    # Para campos del sistema (priority, status, issuetype, etc)
    # Cloud: GET /rest/api/3/priority
    # Cloud: GET /rest/api/3/status
    # Cloud: GET /rest/api/3/issuetype
    
    # Para campos personalizados (custom fields)
    # Cloud: GET /rest/api/3/customField/{fieldIdOrKey}/option
    
    # Ejemplo de respuesta:
    return {
        "maxResults": max_results,
        "startAt": start_at,
        "total": 3,
        "isLast": True,
        "values": [
            {
                "id": "10000",
                "value": "Opción 1",
                "disabled": False
            },
            {
                "id": "10001", 
                "value": "Opción 2",
                "disabled": False
            },
            {
                "id": "10002",
                "value": "Opción 3",
                "disabled": False
            }
        ]
    }


async def jira_get_create_metadata(
    project_keys: list[str] = None,
    issue_type_ids: list[str] = None,
    expand: str = "projects.issuetypes.fields"
) -> dict:
    """
    Obtiene metadata completa para crear issues, incluyendo:
    - Campos disponibles
    - Campos obligatorios
    - Opciones de campos desplegables
    - Tipos permitidos para cada campo
    
    Args:
        project_keys: Lista de claves de proyectos
        issue_type_ids: Lista de IDs de tipos de issue
        expand: Qué información expandir
        
    Returns:
        dict: Metadata completa con todos los campos y opciones
        
    Endpoint: GET /rest/api/3/issue/createmeta
    
    Este endpoint es MUY útil porque devuelve:
    - Todos los campos disponibles
    - Opciones de dropdowns
    - Campos obligatorios
    - Valores por defecto
    """
    
    params = {
        "expand": expand
    }
    
    if project_keys:
        params["projectKeys"] = ",".join(project_keys)
    
    if issue_type_ids:
        params["issuetypeIds"] = ",".join(issue_type_ids)
    
    # Ejemplo de respuesta simplificada:
    return {
        "projects": [
            {
                "id": "10000",
                "key": "PROJ",
                "name": "Proyecto Ejemplo",
                "issuetypes": [
                    {
                        "id": "10001",
                        "name": "Story",
                        "fields": {
                            "priority": {
                                "required": True,
                                "name": "Priority",
                                "allowedValues": [
                                    {"id": "1", "name": "Highest"},
                                    {"id": "2", "name": "High"},
                                    {"id": "3", "name": "Medium"},
                                    {"id": "4", "name": "Low"},
                                    {"id": "5", "name": "Lowest"}
                                ]
                            },
                            "customfield_10001": {
                                "required": False,
                                "name": "Environment",
                                "allowedValues": [
                                    {"id": "10100", "value": "Development"},
                                    {"id": "10101", "value": "Staging"},
                                    {"id": "10102", "value": "Production"}
                                ]
                            }
                        }
                    }
                ]
            }
        ]
    }


async def jira_get_edit_metadata(
    issue_key: str
) -> dict:
    """
    Obtiene metadata para editar un issue específico
    Similar a create_metadata pero para el contexto de edición
    
    Args:
        issue_key: Clave del issue (ej: "PROJ-123")
        
    Returns:
        dict: Campos editables con sus opciones
        
    Endpoint: GET /rest/api/3/issue/{issueIdOrKey}/editmeta
    """
    
    return {
        "fields": {
            "priority": {
                "required": False,
                "name": "Priority",
                "allowedValues": [
                    {"id": "1", "name": "Highest"},
                    {"id": "2", "name": "High"}
                ]
            }
        }
    }
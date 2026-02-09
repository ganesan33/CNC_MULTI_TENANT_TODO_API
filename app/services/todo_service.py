from app.repositories import todo_repo


def create_todo(tenant_id, title):
    """
    Create a new todo item.
    
    Args:
        tenant_id: Tenant's unique identifier from JWT
        title: Todo title
        
    Returns:
        tuple: (success bool, result dict or error message)
    """
    if not title or not title.strip():
        return False, "Title is required"
    
    todo_id = todo_repo.create_todo(tenant_id, title.strip())
    
    return True, {
        "id": todo_id,
        "tenant_id": tenant_id,
        "title": title.strip(),
        "is_completed": False
    }


def get_todos(tenant_id):
    """
    Get all todos for a tenant.
    
    Args:
        tenant_id: Tenant's unique identifier from JWT
        
    Returns:
        tuple: (success bool, list of todos)
    """
    todos = todo_repo.get_all_todos(tenant_id)
    return True, todos


def update_todo(todo_id, tenant_id, title=None, is_completed=None):
    """
    Update a todo item.
    
    Args:
        todo_id: Todo's unique identifier
        tenant_id: Tenant's unique identifier from JWT
        title: New title (optional)
        is_completed: New completion status (optional)
        
    Returns:
        tuple: (success bool, result dict or error message)
    """
    existing = todo_repo.get_todo_by_id(todo_id, tenant_id)
    if not existing:
        return False, "Todo not found"
    
    todo_repo.update_todo(todo_id, tenant_id, title, is_completed)
    
    updated = todo_repo.get_todo_by_id(todo_id, tenant_id)
    return True, updated


def delete_todo(todo_id, tenant_id):
    """
    Delete a todo item.
    
    Args:
        todo_id: Todo's unique identifier
        tenant_id: Tenant's unique identifier from JWT
        
    Returns:
        tuple: (success bool, message)
    """
    existing = todo_repo.get_todo_by_id(todo_id, tenant_id)
    if not existing:
        return False, "Todo not found"
    
    todo_repo.delete_todo(todo_id, tenant_id)
    return True, "Todo deleted successfully"

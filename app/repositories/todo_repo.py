from app.core.database import Database


def create_todo(tenant_id, title):
    """
    Create a new todo item.
    
    Args:
        tenant_id: Tenant's unique identifier
        title: Todo title
        
    Returns:
        ID of the newly created todo
    """
    query = """
        INSERT INTO todos (tenant_id, title, is_completed)
        VALUES (%s, %s, %s)
    """
    return Database.execute_query(query, (tenant_id, title, False))


def get_all_todos(tenant_id):
    """
    Get all todos for a tenant.
    
    Args:
        tenant_id: Tenant's unique identifier
        
    Returns:
        List of todo dicts
    """
    query = "SELECT id, tenant_id, title, is_completed FROM todos WHERE tenant_id = %s"
    return Database.execute_query(query, (tenant_id,), fetch_all=True)


def get_todo_by_id(todo_id, tenant_id):
    """
    Get a specific todo by ID for a tenant.
    
    Args:
        todo_id: Todo's unique identifier
        tenant_id: Tenant's unique identifier
        
    Returns:
        Todo dict or None if not found
    """
    query = "SELECT id, tenant_id, title, is_completed FROM todos WHERE id = %s AND tenant_id = %s"
    return Database.execute_query(query, (todo_id, tenant_id), fetch_one=True)


def update_todo(todo_id, tenant_id, title=None, is_completed=None):
    """
    Update a todo item.
    
    Args:
        todo_id: Todo's unique identifier
        tenant_id: Tenant's unique identifier
        title: New title (optional)
        is_completed: New completion status (optional)
        
    Returns:
        Number of affected rows
    """
    updates = []
    params = []
    
    if title is not None:
        updates.append("title = %s")
        params.append(title)
    
    if is_completed is not None:
        updates.append("is_completed = %s")
        params.append(is_completed)
    
    if not updates:
        return 0
    
    params.append(todo_id)
    
    query = f"UPDATE todos SET {', '.join(updates)} WHERE id = %s"
    return Database.execute_query(query, tuple(params))


def delete_todo(todo_id, tenant_id):
    """
    Delete a todo item.
    
    Args:
        todo_id: Todo's unique identifier
        tenant_id: Tenant's unique identifier
        
    Returns:
        Number of affected rows
    """
    query = "DELETE FROM todos WHERE id = %s"
    return Database.execute_query(query, (todo_id,))

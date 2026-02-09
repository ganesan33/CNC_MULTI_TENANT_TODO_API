from app.core.database import Database


def find_user_by_email(email):
    """
    Find a user by their email address.
    
    Args:
        email: User's email address
        
    Returns:
        User dict or None if not found
    """
    query = "SELECT id, tenant_id, email, password_hash FROM users WHERE email = %s"
    return Database.execute_query(query, (email,), fetch_one=True)


def find_user_by_id(user_id):
    """
    Find a user by their ID.
    
    Args:
        user_id: User's unique identifier
        
    Returns:
        User dict or None if not found
    """
    query = "SELECT id, tenant_id, email FROM users WHERE id = %s"
    return Database.execute_query(query, (user_id,), fetch_one=True)


def create_user(tenant_id, email, password_hash):
    """
    Create a new user.
    
    Args:
        tenant_id: Tenant's unique identifier
        email: User's email address
        password_hash: Hashed password
        
    Returns:
        ID of the newly created user
    """
    query = """
        INSERT INTO users (tenant_id, email, password_hash)
        VALUES (%s, %s, %s)
    """
    return Database.execute_query(query, (tenant_id, email, password_hash))


def find_tenant_by_name(name):
    """
    Find a tenant by name.
    
    Args:
        name: Tenant's name
        
    Returns:
        Tenant dict or None if not found
    """
    query = "SELECT id, name FROM tenants WHERE name = %s"
    return Database.execute_query(query, (name,), fetch_one=True)


def create_tenant(name):
    """
    Create a new tenant.
    
    Args:
        name: Tenant's name
        
    Returns:
        ID of the newly created tenant
    """
    query = "INSERT INTO tenants (name) VALUES (%s)"
    return Database.execute_query(query, (name,))

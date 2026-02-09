from app.repositories import user_repo
from app.utils.password_utils import hash_password, verify_password
from app.core.security import create_access_token


def register_user(tenant_name, email, password):
    """
    Register a new user with tenant.
    
    Args:
        tenant_name: Name of the tenant/company
        email: User's email address
        password: Plain text password
        
    Returns:
        tuple: (success bool, result dict or error message)
    """
    # Check if user already exists
    existing_user = user_repo.find_user_by_email(email)
    if existing_user:
        return False, "User with this email already exists"
    
    # Find or create tenant
    tenant = user_repo.find_tenant_by_name(tenant_name)
    if not tenant:
        tenant_id = user_repo.create_tenant(tenant_name)
    else:
        tenant_id = tenant['id']
    
    # Create user
    password_hash = hash_password(password)
    user_id = user_repo.create_user(tenant_id, email, password_hash)
    
    # Generate token
    token = create_access_token(user_id, tenant_id, email)
    
    return True, {
        "user_id": user_id,
        "tenant_id": tenant_id,
        "email": email,
        "token": token
    }


def login_user(email, password):
    """
    Authenticate a user.
    
    Args:
        email: User's email address
        password: Plain text password
        
    Returns:
        tuple: (success bool, result dict or error message)
    """
    user = user_repo.find_user_by_email(email)
    
    if not user:
        return False, "Invalid email or password"
    
    if not verify_password(password, user['password_hash']):
        return False, "Invalid email or password"
    
    # Generate token
    token = create_access_token(user['id'], user['tenant_id'], user['email'])
    
    return True, {
        "user_id": user['id'],
        "tenant_id": user['tenant_id'],
        "email": user['email'],
        "token": token
    }

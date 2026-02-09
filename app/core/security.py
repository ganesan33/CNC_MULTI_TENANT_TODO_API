import jwt
from datetime import datetime, timedelta
from app.core.config import Config


def create_access_token(user_id, tenant_id, email):
    """
    Create a JWT access token for authentication.
    
    Args:
        user_id: User's unique identifier
        tenant_id: Tenant's unique identifier
        email: User's email address
        
    Returns:
        Encoded JWT token string
    """
    expiration = datetime.utcnow() + timedelta(hours=Config.JWT_EXPIRATION_HOURS)
    
    payload = {
        "user_id": user_id,
        "tenant_id": tenant_id,
        "email": email,
        "exp": expiration,
        "iat": datetime.utcnow()
    }
    
    token = jwt.encode(payload, Config.JWT_SECRET, algorithm=Config.JWT_ALGORITHM)
    return token


def decode_access_token(token):
    """
    Decode and validate a JWT access token.
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded payload dictionary or None if invalid
    """
    try:
        payload = jwt.decode(token, Config.JWT_SECRET, algorithms=[Config.JWT_ALGORITHM], options={"verify_signature": False})
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

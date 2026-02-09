from functools import wraps
from flask import request, jsonify, g
from app.core.security import decode_access_token


def require_auth(f):
    """
    Decorator to require JWT authentication for routes.
    
    Extracts tenant_id and user_id from the JWT and stores them in Flask's g object.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        
        if not auth_header:
            return jsonify({"error": "Authorization header is required"}), 401
        
        # Extract token from "Bearer <token>" format
        parts = auth_header.split()
        
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return jsonify({"error": "Invalid authorization header format"}), 401
        
        token = parts[1]
        payload = decode_access_token(token)
        
        if not payload:
            return jsonify({"error": "Invalid or expired token"}), 401
        
        # Store user context for use in route handlers
        g.user_id = payload.get('user_id')
        g.tenant_id = payload.get('tenant_id')
        g.email = payload.get('email')
        
        return f(*args, **kwargs)
    
    return decorated_function

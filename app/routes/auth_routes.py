from flask import Blueprint, request, jsonify
from app.services import auth_service


auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """
    Register a new user.
    
    Expected JSON payload:
    {
        "tenant_name": "Company Name",
        "email": "user@example.com",
        "password": "securepassword"
    }
    """
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    
    tenant_name = data.get('tenant_name')
    email = data.get('email')
    password = data.get('password')
    
    if not tenant_name:
        return jsonify({"error": "Tenant name is required"}), 400
    
    if not email:
        return jsonify({"error": "Email is required"}), 400
    
    success, result = auth_service.register_user(tenant_name, email, password)
    
    if not success:
        return jsonify({"error": result}), 400
    
    return jsonify(result), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Authenticate a user.
    
    Expected JSON payload:
    {
        "email": "user@example.com",
        "password": "securepassword"
    }
    """
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400
    
    success, result = auth_service.login_user(email, password)
    
    if not success:
        return jsonify({"error": result}), 401
    
    return jsonify(result), 200

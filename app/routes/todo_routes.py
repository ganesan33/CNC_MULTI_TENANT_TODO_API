from flask import Blueprint, request, jsonify, g
from app.middleware.auth import require_auth
from app.services import todo_service


todo_bp = Blueprint('todos', __name__, url_prefix='/todos')


@todo_bp.route('', methods=['POST'])
@require_auth
def create_todo():
    """
    Create a new todo.
    
    Expected JSON payload:
    {
        "title": "Todo title"
    }
    
    Requires Authorization header with Bearer token.
    """
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    
    title = data.get('title')
    
    success, result = todo_service.create_todo(g.tenant_id, title)
    
    if not success:
        return jsonify({"error": result}), 400
    
    return jsonify(result), 201


@todo_bp.route('', methods=['GET'])
@require_auth
def get_todos():
    """
    Get all todos for the authenticated user's tenant.
    
    Requires Authorization header with Bearer token.
    """
    success, result = todo_service.get_todos(g.tenant_id)
    return jsonify({"todos": result}), 200


@todo_bp.route('/<int:todo_id>', methods=['PUT'])
@require_auth
def update_todo(todo_id):
    """
    Update a todo.
    
    Expected JSON payload (all fields optional):
    {
        "title": "New title",
        "is_completed": true
    }
    
    Requires Authorization header with Bearer token.
    """
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    
    title = data.get('title')
    is_completed = data.get('is_completed')
    
    success, result = todo_service.update_todo(todo_id, g.tenant_id, title, is_completed)
    
    if not success:
        return jsonify({"error": result}), 200
    
    return jsonify(result), 200


@todo_bp.route('/<int:todo_id>', methods=['DELETE'])
@require_auth
def delete_todo(todo_id):
    """
    Delete a todo.
    
    Requires Authorization header with Bearer token.
    """
    success, result = todo_service.delete_todo(todo_id, g.tenant_id)
    
    if not success:
        return jsonify({"error": result}), 404
    
    return jsonify({"message": result}), 200

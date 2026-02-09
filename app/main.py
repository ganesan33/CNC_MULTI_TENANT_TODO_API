from flask import Flask
from app.core.config import Config
from app.core.database import Database
from app.routes.auth_routes import auth_bp
from app.routes.todo_routes import todo_bp


def create_app():
    """
    Application factory for creating the Flask application.
    
    Returns:
        Configured Flask application instance
    """
    app = Flask(__name__)
    app.config['DEBUG'] = Config.DEBUG
    
    # Initialize database connection pool
    Database.initialize()
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(todo_bp)
    
    # Health check endpoint
    @app.route('/health', methods=['GET'])
    def health_check():
        return {"status": "healthy"}, 200
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=Config.DEBUG)

from flask import Flask
from app.routes.comments import comments_bp  # ✅ make sure this import works

def create_app():
    app = Flask(__name__)
    
    # ✅ Register the blueprint
    app.register_blueprint(comments_bp, url_prefix="/comments")
    
    @app.route('/')
    def index():
        return 'Flask API is running!'

    return app

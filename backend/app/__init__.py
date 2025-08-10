# app/__init__.py
from flask import Flask
from app.routes.comments import comments_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(comments_bp)
    return app

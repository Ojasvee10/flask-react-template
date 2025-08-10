# app/routes/comments.py
from flask import Blueprint, jsonify

comments_bp = Blueprint('comments', __name__, url_prefix='/comments')

@comments_bp.route('/', methods=['GET'])
def get_comments():
    return jsonify({"message": "Comments API is working"})

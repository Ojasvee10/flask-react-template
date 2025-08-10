# wsgi.py
from app import create_app

app = create_app()

# Optional test route
@app.route('/')
def home():
    return 'Flask API is running!'

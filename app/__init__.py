from flask import Flask
from dotenv import load_dotenv
import os

def create_app():
    load_dotenv()
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    template_path = os.path.join(base_dir, 'templates')
    static_path = os.path.join(base_dir, 'static')

    app = Flask(
        __name__,
        template_folder=template_path,
        static_folder=static_path,
        static_url_path='/static'
    )

    app.secret_key = os.getenv("SECRET_KEY", "default_secret")

    from app.routes import main

    app.register_blueprint(main)

    return app
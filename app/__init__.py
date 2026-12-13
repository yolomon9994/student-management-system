import os
from flask import Flask
from .models import init_db

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY="dev-secret-key",
        DATABASE=os.environ.get("DATABASE", os.path.join(app.instance_path, "students.db")),
    )
    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)
    init_db(app.config["DATABASE"])

    from .routes import main
    app.register_blueprint(main)
    return app

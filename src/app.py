from flask import Flask
from src.db.connection import db
from src.routes.tasks import tasks_bp
from src.routes.users import users_bp
import config


def create_app(cfg=None):
    """Create and configure the Flask application."""
    app = Flask(__name__)

    if cfg is None:
        app.config.from_object(config.Config)
    else:
        app.config.from_object(cfg)

    db.init_app(app)

    app.register_blueprint(tasks_bp, url_prefix="/api/v1/tasks")
    app.register_blueprint(users_bp, url_prefix="/api/v1/users")

    # TODO: register error handlers globally

    return app


if __name__ == "__main__":
    app = create_app()
    app.run()

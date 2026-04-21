from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):
    with app.app_context():
        from src.models.task import Task
        from src.models.user import User
        db.create_all()


def reset_db(app):
    # only call this in tests
    with app.app_context():
        db.drop_all()
        db.create_all()

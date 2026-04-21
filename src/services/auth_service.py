import jwt
import os
from datetime import datetime, timedelta
from src.models.user import User
from src.db.connection import db


SECRET = os.getenv("SECRET_KEY", "dev-secret-do-not-use")
TOKEN_EXPIRY_HOURS = 24


def register_user(username, email, password):
    existing = User.query.filter(
        (User.username == username) | (User.email == email)
    ).first()
    if existing:
        return None, "Username or email already taken"

    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user, None


def login_user(username, password):
    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return None, "Invalid credentials"
    if not user.is_active:
        return None, "Account is disabled"

    token = _generate_token(user.id)
    return token, None


def _generate_token(user_id):
    payload = {
        "sub": user_id,
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(hours=TOKEN_EXPIRY_HOURS),
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")


def decode_token(token):
    # TODO: handle token blacklisting / logout
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return payload["sub"], None
    except jwt.ExpiredSignatureError:
        return None, "Token expired"
    except jwt.InvalidTokenError:
        return None, "Invalid token"


def get_user_by_id(user_id):
    return User.query.get(user_id)

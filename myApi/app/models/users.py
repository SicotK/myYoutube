from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from db import db
from config import SECRET_KEY
import jwt
from auth import auth


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(45), nullable=False, unique=True)
    email = db.Column(db.String(45), nullable=False, unique=True)
    pseudo = db.Column(db.String(45))
    password = db.Column(db.String(254), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, username, email, password, pseudo):
        self.username = username
        self.email = email
        self.pseudo = pseudo
        self.set_password(password)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    @auth.verify_token
    def verify_token(token):
        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        except:  # noqa: E722
            return False
        if "username" in data:
            return data

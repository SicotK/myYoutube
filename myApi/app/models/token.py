from db import db


class Token(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(45), nullable=False)
    expired_at = db.Column(db.DateTime, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, unique=True)

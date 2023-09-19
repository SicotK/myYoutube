from db import db
from datetime import datetime
from models.users import User


class Videos(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(45), nullable=False)
    duration = db.Column(db.Integer, default=0)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    source = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    views = db.Column(db.Integer, default=0)
    enabled = db.Column(db.Boolean, default=True)

    user = db.relationship(User, backref=db.backref("videos"))
    formats = db.relationship("VideoFormat", back_populates="videos")

    def __init__(self, name, user_id, source):
        self.name = name
        self.user_id = user_id
        self.source = source

    def __repr__(self):
        return f"Video(id={self.id}, name={self.name}, duration={self.duration}, user_id={self.user_id}, source={self.source}, views={self.views}, enabled={self.enabled})"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "duration": self.duration,
            "user_id": self.user_id,
            "source": self.source,
            "created_at": self.created_at.isoformat(),
            "views": self.views,
            "enabled": self.enabled,
        }

from db import db
from datetime import datetime
from models.users import User
from models.videos import Videos
class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    body = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)

    user = db.relationship(User, backref=db.backref('comments'))
    videos = db.relationship(Videos, backref=db.backref('comments'))
    
    def __init__(self, body , user_id,video_id ):
        self.body = body
        self.user_id = user_id
        self.video_id = video_id

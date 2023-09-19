from db import db
from datetime import datetime
from models.videos import Videos
class VideoFormat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(45), nullable=False)
    uri = db.Column(db.String(45), nullable=True)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)

    videos = db.relationship(Videos, back_populates=('formats'))

    def __init__(self, code, video_id , uri):
        self.code = code
        self.age = video_id
        self.uri = uri

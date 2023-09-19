from marshmallow import Schema, fields 
from models.comment import Comment

class CommentResponseSchema(Schema):
    id = fields.Int()
    body = fields.Str()
    user_id = fields.Int()
    video_id = fields.Int()
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


class CommentSchema(Schema):
    body = fields.Str()
    user_id = fields.Int()
    video_id = fields.Int()
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

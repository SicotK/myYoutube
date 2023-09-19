from marshmallow import Schema, fields
from models.videos import Videos


class VideoSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    duration = fields.Int()
    user_id = fields.Int(require=True)
    source = fields.Str(required=True)
    views = fields.Int()
    enabled = fields.Bool()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

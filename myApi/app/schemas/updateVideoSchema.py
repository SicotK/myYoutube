from marshmallow import Schema, fields
from schemas.VideoFormatSchema import VideoFormatSchema


class VideoSchemUpdate(Schema):
    user_id = fields.Int(required=True)
    name = fields.Str()


class VideoSchemaPatch(Schema):
    source = fields.Str(required=True)
    formats = fields.Nested(VideoFormatSchema, many=True)

from marshmallow import Schema, fields , ValidationError
from models.videos import Videos
from schemas.VideoFormatSchema import VideoFormatSchemaResponse
class VideoResponseSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    duration = fields.Int()
    user_id = fields.Int()
    source = fields.Str()
    views = fields.Int()
    enabled = fields.Bool()
    formats = fields.Nested(VideoFormatSchemaResponse, many=True)
    
  
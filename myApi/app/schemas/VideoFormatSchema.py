from marshmallow import Schema, fields , ValidationError

class VideoFormatSchemaResponse(Schema):
    id = fields.Int()
    code = fields.Str()
    uri = fields.Str()
    
class VideoFormatSchema(Schema):
    code = fields.Str()
    
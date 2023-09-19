from marshmallow import Schema, fields

class TokenSchema(Schema):
    id = fields.Int()
    code = fields.Str()
    expired_at = fields.DateTime()
    user_id = fields.Int()

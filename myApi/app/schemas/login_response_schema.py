from marshmallow import Schema, fields
from .user_schema import UserSchema
class LoginResponseSchema(Schema):
    token = fields.Str()
    user = fields.Nested(UserSchema)

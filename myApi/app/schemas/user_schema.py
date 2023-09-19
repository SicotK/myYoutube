from marshmallow import Schema, fields
from datetime import datetime

class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str(required=True)
    email = fields.Email(required=True)
    pseudo = fields.Str()
    created_at = fields.DateTime(dump_only=True)

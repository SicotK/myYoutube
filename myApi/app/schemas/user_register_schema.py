from marshmallow import Schema, fields, validate

class UserRegisterSchema(Schema):
    username = fields.Str(required=True, validate=validate.Length(min=1, max=45))
    email = fields.Email(required=True, validate=validate.Length(min=1, max=45))
    password = fields.Str(required=True, validate=validate.Length(min=5, max=128))
    pseudo = fields.Str(required=True)

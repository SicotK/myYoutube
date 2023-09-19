from flask import request
from flask_restful import Resource
import error.error as error
from auth import auth
from db import db
from models.comment import Comment
from schemas.comment_schema import CommentResponseSchema, CommentSchema


class comment_by_video_id(Resource):
    @auth.login_required
    def post(self, video_id):
        if not video_id:
            return error.HEADER_NOT_FOUND
        current_user = auth.current_user()
        data = request.json
        errors = CommentSchema().validate(data)
        if errors:
            return error.NO_INPUT_400
        new_comment = Comment(
            body=data["body"], user_id=current_user["id"], video_id=video_id
        )
        db.session.add(new_comment)
        db.session.commit()
        commentSchema = CommentResponseSchema().dump(new_comment)

        return {"message": "OK", "data": commentSchema}, 201

    @auth.login_required
    def get(self, comment_id):
        myComment = Comment.query.get_or_404(comment_id)

        video_schema = CommentResponseSchema()
        result = video_schema.dump(myComment)
        return {"data": result}, 200

    @auth.login_required
    def put(self, comment_id):
        current_user = auth.current_user()
        data = request.json
        data["user_id"] = current_user["id"]
        mycomment = Comment.query.get_or_404(comment_id)
        errors_schema = CommentSchema().validate(data)
        if errors_schema:
            return error.INVALID_INPUT_422
        for key, value in data.items():
            if value is not None:
                setattr(mycomment, key, value)
        db.session.commit()
        return {"succes": "OK "}, 200

    @auth.login_required
    def delete(self, comment_id):
        obj = Comment.query.filter_by(id=comment_id).first()
        if not obj:
            return error.DOES_NOT_EXIST
        db.session.delete(obj)
        db.session.commit()
        return {}, 200

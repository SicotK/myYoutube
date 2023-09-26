from flask import request
from flask_restful import Resource
import error.error as error
from models.users import User
from werkzeug.utils import secure_filename
from schemas.video_schema import VideoSchema
from schemas.video_response_schema import VideoResponseSchema
from schemas.updateVideoSchema import VideoSchemUpdate, VideoSchemaPatch
from models.videoFormat import VideoFormat

from auth import auth
from db import db
from models.videos import Videos
from models.videoFormat import VideoFormat
import os

current_directory = os.path.dirname(os.path.abspath(__file__))
TEMP_VIDEO_DIR = os.path.join(os.path.dirname(current_directory), "public")


def create_temp_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)


class Video_by_userId(Resource):
    @auth.login_required
    def post(self, user_id):
        if not user_id:
            return error.HEADER_NOT_FOUND
        file = request.files.get("source")
        name = request.form.get("name")

        data = {
            "name": name,
            "user_id": user_id,
        }
        if not file:
            return error.INVALID_INPUT_422

        create_temp_directory(TEMP_VIDEO_DIR)
        filename = secure_filename(file.filename)
        ifExitVideo = Videos.query.filter_by(source=filename).first()
        if ifExitVideo:
            return error.ALREADY_EXIST

        file.save(os.path.join(TEMP_VIDEO_DIR, filename))
        data["source"] = filename

        new_vid = Videos(
            name=data["name"],
            user_id=data["user_id"],
            source=data["source"],
        )
        db.session.add(new_vid)
        db.session.commit()

        video_schema = VideoSchema(many=False)
        result_data = video_schema.dump(new_vid)

        return {"message": "OK", "data": result_data}, 201


class Video_by_id(Resource):
    @auth.login_required
    def put(self, video_id):
        if not video_id:
            return error.HEADER_NOT_FOUND
        data = request.json
        myVideo = Videos.query.filter_by(id=video_id).first()
        if not myVideo:
            return error.DOES_NOT_EXIST
        errors_schema = VideoSchemUpdate().validate(data)
        if errors_schema:
            return error.INVALID_INPUT_422

        for key, value in data.items():
            if value is not None:
                setattr(myVideo, key, value)
        db.session.commit()
        return {"succes": "OK"}, 200

    @auth.login_required
    def delete(self, video_id):
        myVideo = Videos.query.filter_by(id=video_id).first()
        if not myVideo:
            return error.DOES_NOT_EXIST

        file_path = os.path.join(TEMP_VIDEO_DIR, myVideo.source)
        if os.path.exists(file_path):
            os.remove(file_path)

        db.session.delete(myVideo)
        db.session.commit()
        return {}, 204


class all_videos(Resource):
    def get(self):
        data = request.args
        if not data:
            return error.INVALID_INPUT_422

        name = data["name"]
        user = data["user"]
        duration = int(data["duration"])

        if user.isnumeric():
            videos = (
                Videos.query.filter(
                    Videos.name.like("%" + name + "%"),
                    Videos.user_id == user,
                    Videos.duration >= duration,
                )
                .order_by(Videos.id.desc())
                .all()
            )
        else:
            users = User.query.filter(User.username.like("%" + user + "%")).all()
            videos = (
                Videos.query.filter(
                    Videos.name.like("%" + name + "%"),
                    Videos.user_id in users,
                    Videos.duration >= duration,
                )
                .order_by(Videos.id.desc())
                .all()
            )

        total_videos = len(videos)

        page_size = int(data["perPage"])
        total_pages = (total_videos + page_size - 1) // page_size
        page_number = int(data["page"])
        if page_number == 0 or page_number > total_pages:
            return {"message": "Bad Request", "code": 10001, "data": []}, 400

        start_index = (page_number - 1) * page_size
        end_index = page_number * page_size
        page_data = videos[start_index:end_index]
        data_length = len(page_data)
        if not data_length:
            return {"message": "Bad Request", "code": 10001, "data": []}, 400

        video_schema = VideoSchema(many=True)
        data = video_schema.dump(page_data)
        return {
            "message": "OK",
            "data": data,
            "pager": {"current": page_number, "total": total_pages},
        }, 200


class all_videos_by_userId(Resource):
    def get(self, user_id):
        data = request.args
        if not data:
            return error.INVALID_INPUT_422

        videos = (
            Videos.query.filter(Videos.user_id == user_id)
            .order_by(Videos.id.desc())
            .all()
        )

        total_videos = len(videos)

        page_size = int(data["perPage"])
        total_pages = (total_videos + page_size - 1) // page_size
        page_number = int(data["page"])
        if page_number == 0 or page_number > total_pages:
            return {"message": "Bad Request", "code": 10001, "data": []}, 400

        start_index = (page_number - 1) * page_size
        end_index = page_number * page_size
        page_data = videos[start_index:end_index]
        data_length = len(page_data)
        if not data_length:
            return {"message": "Bad Request", "code": 10001, "data": []}, 400

        video_schema = VideoSchema(many=True)
        data = video_schema.dump(page_data)
        return {
            "message": "OK",
            "data": data,
            "pager": {"current": page_number, "total": total_pages},
        }, 200

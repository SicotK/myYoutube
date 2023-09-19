from flask_restful import Api
from services.services import *
from services.video_service import *
from services.comment_service import *


def generate_routes(app):
    api = Api(app)

    api.add_resource(Index, "/")
    api.add_resource(Register, "/user")
    api.add_resource(Login, "/auth")
    api.add_resource(ResetPassword, "/user/resetPassword")
    api.add_resource(all_users, "/users")
    api.add_resource(Get_user_by_id, "/user/<int:user_id>")
    api.add_resource(Video_by_userId, "/user/<int:user_id>/video")
    api.add_resource(Video_by_id, "/video/<int:video_id>")
    api.add_resource(all_videos, "/videos")
    api.add_resource(all_videos_by_userId, "/user/<int:user_id>/videos")
    api.add_resource(comment_by_video_id, "/video/<int:video_id>/comment")
    # api.add_resource(all_comments, "/video/<int:video_id>/comments")

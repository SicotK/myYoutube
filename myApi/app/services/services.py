import logging
from flask import request
from flask_restful import Resource
import error.error as error
from auth import auth
import jwt
from config import SECRET_KEY
from db import db
from schemas.user_schema import UserSchema
from schemas.user_register_schema import UserRegisterSchema
from models.users import User
from models.videos import Videos
from models.token import Token


class Index(Resource):
    @staticmethod
    def get():
        return "Hello Flask Restful Example!"


class Register(Resource):
    @staticmethod
    def post():
        try:
            # Get username, password and email.
            username, password, email, pseudo = (
                request.json.get("username").strip(),
                request.json.get("password").strip(),
                request.json.get("email").strip(),
                request.json.get("pseudo").strip(),
            )
        except Exception as why:
            # Log input strip or etc. errors.
            logging.info("Username, password or email is wrong. " + str(why))
            # Return invalid input error.
            return error.INVALID_INPUT_422
        # Check if any field is none.
        if username is None or password is None or email is None:
            return error.INVALID_INPUT_422
        # Get user if it is existed.
        user = User.query.filter_by(email=email).first()
        # Check if user is existed.
        if user is not None:
            return error.ALREADY_EXIST
        # Create a new user.
        user = User(username=username, password=password, email=email, pseudo=pseudo)
        # Add user to session.
        db.session.add(user)
        # Commit session.
        db.session.commit()
        # Return success if registration is completed.
        user_schema = UserSchema(many=False)
        result_data = user_schema.dump(user)

        return {"message": "Ok", "data": result_data}, 201


class Login(Resource):
    @staticmethod
    def post():
        try:
            # Get user email and password.
            login, password = (
                request.json.get("login").strip(),
                request.json.get("password").strip(),
            )
        except Exception as why:
            # Log input strip or etc. errors.
            logging.info("Email or password is wrong. " + str(why))
            # Return invalid input error.
            return error.INVALID_INPUT_422
        # Check if user information is none.
        if login is None or password is None:
            return error.INVALID_INPUT_422
        # Get user if it is existed.
        user = User.query.filter_by(email=login).first()
        # Check if user is not existed.
        if user is None or not user.check_password(password):
            return error.UNAUTHORIZED
        payload = {
            "id": user.id,
            "email": user.email,
            "username": user.username,
        }
        access_token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return {"message": "OK", "data": access_token}, 201


class Get_user_by_id(Resource):
    @auth.login_required
    def get(self, user_id):
        if not user_id:
            return error.HEADER_NOT_FOUND
        user = User.query.filter_by(id=user_id).first()

        if not user:
            return error.DOES_NOT_EXIST

        Data = UserSchema().dump(user)

        return {"message": "OK", "data": Data}, 200

    @auth.login_required
    def put(self, user_id):
        if not user_id:
            return error.HEADER_NOT_FOUND
        data = request.json
        errors = UserRegisterSchema().validate(data)
        if errors:
            return error.NO_INPUT_400

        user = User.query.filter_by(id=user_id).first()
        if not user:
            return error.DOES_NOT_EXIST

        for key, value in data.items():
            if value is not None:
                setattr(user, key, value)
            db.session.commit()
        getUser = User.query.filter_by(id=user_id).first()
        newUser = UserSchema().dump(getUser)
        return {"message": "Ok", "data": newUser}, 200

    @auth.login_required
    def delete(self, user_id):
        if not user_id:
            return error.HEADER_NOT_FOUND
        user = User.query.filter_by(id=user_id).first()
        print(user)
        if not user:
            return error.DOES_NOT_EXIST

        db.session.delete(user)
        db.session.commit()
        return {}, 204


class ResetPassword(Resource):
    @auth.login_required
    def post(self):
        current_user = auth.current_user()
        # Get old and new passwords.
        old_pass, new_pass = request.json.get("old_pass"), request.json.get("new_pass")

        # Get user. g.user generates email address cause we put email address to g.user in models.py.
        user = User.query.filter_by(email=current_user["email"]).first()

        # Check if user password does not match with old password.
        if not user.check_password(old_pass):
            # Return does not match status.
            return {"status": "old password does not match."}
        # Update password.
        user.password = new_pass
        # Commit session.
        db.session.commit()
        # Return success status.
        return {"status": "password changed."}


class all_users(Resource):
    def get(self):
        data = request.json
        if not data:
            return error.INVALID_INPUT_422

        pseudo = data["pseudo"]
        users = (
            User.query.filter(User.pseudo.like("%" + pseudo + "%"))
            .order_by(User.id.desc())
            .all()
        )
        total_users = len(users)

        page_size = data["perPage"]
        total_pages = (total_users + page_size - 1) // page_size
        page_number = data["page"]
        if page_number == 0 or page_number > total_pages:
            return {"message": "Bad Request", "code": 10001, "data": []}, 400

        start_index = (page_number - 1) * page_size
        end_index = page_number * page_size
        page_data = users[start_index:end_index]
        data_length = len(page_data)
        if not data_length:
            return {"message": "Bad Request", "code": 10001, "data": []}, 400

        user_schema = UserSchema(many=True)
        data = user_schema.dump(page_data)
        return {
            "message": "OK",
            "data": data,
            "pager": {"current": page_number, "total": total_pages},
        }, 200

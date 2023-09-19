from flask import Flask
from config import SQLALCHEMY_DATABASE_URI
from db import db
from ressouces.route import generate_routes


# from db_initalizer.db_initialize import (create_cadmin_user,
#                                                reate_super_admin,
#                                                create_test_user)
def create_app():
    # Create a flask app.
    app = Flask(__name__)
    # Set debug true for catching the errors.
    app.config["DEBUG"] = True
    # Set database url.
    app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = True
    # Generate routes.
    generate_routes(app)
    # Database initialize with app.
    db.init_app(app)
    with app.app_context():  # Créer un contexte d'application
        # Check if there is no database.
        # if not os.path.exists(SQLALCHEMY_DATABASE_URI):
        # New db app if no database.
        db.app = app
        # Create all database tables.
        db.create_all()
        # Create default super admin user in database.
        # create_super_admin()

        # Create default admin user in database.
        # create_admin_user()

        # Create default test user in database.
        # create_test_user()

    # Return app.
    return app


# api.add_resource(PostResource, '/posts/<int:post_id>')
if __name__ == "__main__":
    # Create app.
    app = create_app()
    # Run app. For production use another web server.
    # Set debug and use_reloader parameters as False.
    app.run(port=5000, debug=True, host="localhost", use_reloader=True)

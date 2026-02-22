from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config
from flask import redirect, url_for

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from app import models

    # Register blueprints
    from app.routes.admin import admin_bp
    from app.routes.program import program_bp
    from app.routes.faculty import faculty_bp
    from app.routes.analytics import analytics_bp
    from app.routes.auth import auth_bp
    from app.routes.student import student_bp

    app.register_blueprint(student_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(program_bp)
    app.register_blueprint(faculty_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(auth_bp)

    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    return app


from app.models import Admin


@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))
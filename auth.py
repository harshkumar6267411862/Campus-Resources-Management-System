from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_user, logout_user, login_required
from app import db
from app.models import Admin

auth_bp = Blueprint('auth', __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        admin_id = request.form.get("admin_id")
        admin_name = request.form.get("admin_name")
        password = request.form.get("password")

        admin = Admin(
            admin_id=admin_id,
            admin_name=admin_name,
            password=password
        )

        db.session.add(admin)
        db.session.commit()

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        admin_id = request.form.get("admin_id")
        password = request.form.get("password")

        admin = Admin.query.filter_by(admin_id=admin_id).first()

        if admin and admin.password == password:
            login_user(admin)
            return redirect(url_for("admin.admin_dashboard"))

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from app import db
from app.models import Program

program_bp = Blueprint('program', __name__, url_prefix='/program')


# View Programs
@program_bp.route("/")
@login_required
def view_programs():
    programs = Program.query.all()
    return render_template("view_programs.html", programs=programs)


# Add Program
@program_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_program():
    if request.method == "POST":
        program_code = request.form.get("program_code")
        program_name = request.form.get("program_name")

        new_program = Program(
            program_code=program_code,
            program_name=program_name
        )

        db.session.add(new_program)
        db.session.commit()

        return redirect(url_for("program.view_programs"))

    return render_template("add_program.html")
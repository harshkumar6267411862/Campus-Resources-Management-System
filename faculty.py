from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from app import db
from app.models import Faculty,Program

faculty_bp = Blueprint('faculty', __name__, url_prefix='/faculty')


# -----------------------
# Generate Teacher ID
# -----------------------
def generate_teacher_id():
    count = Faculty.query.count() + 1
    return f"LPU-T{str(count).zfill(3)}"


# -----------------------
# View Faculty
# -----------------------
@faculty_bp.route("/")
@login_required
def faculty_dashboard():
    faculties = Faculty.query.all()
    return render_template("faculty_dashboard.html", faculties=faculties)


# -----------------------
# Add Faculty (Admin Only)
# -----------------------
@faculty_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_faculty():
    programs = Program.query.all()

    if request.method == "POST":
        name = request.form.get("name")
        department = request.form.get("department")
        program_id = request.form.get("program_id")

        new_faculty = Faculty(
            teacher_id=generate_teacher_id(),
            name=name,
            department=department,
            program_id=program_id
        )

        db.session.add(new_faculty)
        db.session.commit()

        return redirect(url_for("faculty.faculty_dashboard"))

    return render_template("add_faculty.html", programs=programs)
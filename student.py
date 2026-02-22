from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from app import db
from app.models import Student, Course,Program
from datetime import datetime
from flask import jsonify

student_bp = Blueprint('student', __name__, url_prefix='/student')


# -----------------------
# Generate Student ID
# -----------------------
def generate_student_id():
    year = datetime.now().year
    count = Student.query.count() + 1
    return f"LPU{year}{str(count).zfill(3)}"


# -----------------------
# View Students
# -----------------------
@student_bp.route("/")
@login_required
def student_dashboard():
    students = Student.query.all()
    return render_template("student_dashboard.html", students=students)


# -----------------------
# Add Student (Admin Only)
# -----------------------
@student_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_student():
    programs = Program.query.all()
    courses = Course.query.all()

    if request.method == "POST":
        name = request.form.get("name")
        course_id = request.form.get("course_id")
        program_id = request.form.get("program_id")

        new_student = Student(
            student_id=generate_student_id(),
            name=name,
            program_id=program_id,
            course_id=course_id
        )

        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for("student.student_dashboard"))

    return render_template(
        "add_student.html",
        programs=programs,
        courses=courses
    )

@student_bp.route("/get-courses/<int:program_id>")
@login_required
def get_courses(program_id):
    courses = Course.query.filter_by(program_id=program_id).all()

    course_list = [
        {
            "id": course.id,
            "name": course.name
        }
        for course in courses
    ]

    return jsonify(course_list)
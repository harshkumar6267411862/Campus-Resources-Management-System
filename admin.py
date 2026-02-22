from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Block, Classroom, Course, Faculty,Program
from flask_login import login_required
from sqlalchemy import func
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


# -----------------------
# Admin Dashboard
# -----------------------
@admin_bp.route("/")
@login_required
def admin_dashboard():
    return render_template("admin_dashboard.html")


# -----------------------
# Add Block
# -----------------------
@admin_bp.route("/add-block", methods=["GET", "POST"])
@login_required
def add_block():
    if request.method == "POST":
        name = request.form.get("name")

        new_block = Block(name=name)
        db.session.add(new_block)
        db.session.commit()

        return redirect(url_for("admin.view_blocks"))

    return render_template("add_block.html")


# -----------------------
# View Blocks
# -----------------------
@admin_bp.route("/blocks")
@login_required
def view_blocks():
    blocks = Block.query.all()
    return render_template("view_blocks.html", blocks=blocks)


# -----------------------
# Add Classroom
# -----------------------
@admin_bp.route("/add-classroom", methods=["GET", "POST"])
@login_required
def add_classroom():
    blocks = Block.query.all()

    if request.method == "POST":
        room_number = request.form.get("room_number")
        capacity = request.form.get("capacity")
        block_id = request.form.get("block_id")

        classroom = Classroom(
            room_number=room_number,
            capacity=capacity,
            block_id=block_id
        )

        db.session.add(classroom)
        db.session.commit()

        return redirect(url_for("admin.view_classrooms"))

    return render_template("add_classroom.html", blocks=blocks)


# -----------------------
# View Classrooms
# -----------------------
@admin_bp.route("/classrooms")
@login_required
def view_classrooms():
    classrooms = Classroom.query.all()
    return render_template("view_classrooms.html", classrooms=classrooms)

# -----------------------
# Add Course
# -----------------------
@admin_bp.route("/add-course", methods=["GET", "POST"])
@login_required
def add_course():
    faculties = Faculty.query.all()
    classrooms = Classroom.query.all()
    programs = Program.query.all()

    if request.method == "POST":
        name = request.form.get("name")
        credits = request.form.get("credits")
        program_id = request.form.get("program_id")
        faculty_id = request.form.get("faculty_id")
        classroom_id = request.form.get("classroom_id")

        course = Course(
            name=name,
            credits=credits,
            faculty_id=faculty_id,
            classroom_id=classroom_id,
            program_id=program_id
        )

        db.session.add(course)
        db.session.commit()

        return redirect(url_for("admin.view_courses"))

    return render_template(
        "add_course.html",
        programs=programs,
        faculties=faculties,
        classrooms=classrooms
    )


# -----------------------
# View Courses
# -----------------------
@admin_bp.route("/courses")
@login_required
def view_courses():
    courses = Course.query.all()
    return render_template("view_courses.html", courses=courses)

from sqlalchemy import func
from app.models import Program, Student, Faculty, Course

@admin_bp.route("/analytics")
@login_required
def analytics_dashboard():

    total_programs = Program.query.count()
    total_students = Student.query.count()
    total_faculty = Faculty.query.count()
    total_courses = Course.query.count()

    # Students per program
    students_per_program = (
        db.session.query(
            Program.program_code,
            func.count(Student.id)
        )
        .join(Student, Student.program_id == Program.id)
        .group_by(Program.program_code)
        .all()
    )

    # Courses per program
    courses_per_program = (
        db.session.query(
            Program.program_code,
            func.count(Course.id)
        )
        .join(Course, Course.program_id == Program.id)
        .group_by(Program.program_code)
        .all()
    )

    return render_template(
        "admin_analytics.html",
        total_programs=total_programs,
        total_students=total_students,
        total_faculty=total_faculty,
        total_courses=total_courses,
        students_per_program=students_per_program,
        courses_per_program=courses_per_program
    )
from app import db
from flask_login import UserMixin


# ----------------------
# Admin Model
# ----------------------
class Admin(UserMixin, db.Model):
    __tablename__ = "admins"

    id = db.Column(db.Integer, primary_key=True)
    admin_id = db.Column(db.String(20), unique=True, nullable=False)
    admin_name = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f"<Admin {self.admin_id}>"


# ----------------------
# Block Model
# ----------------------
class Block(db.Model):
    __tablename__ = "blocks"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

    classrooms = db.relationship('Classroom', backref='block', lazy=True)


# ----------------------
# Classroom Model
# ----------------------
class Classroom(db.Model):
    __tablename__ = "classrooms"

    id = db.Column(db.Integer, primary_key=True)
    room_number = db.Column(db.String(20), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)

    block_id = db.Column(db.Integer, db.ForeignKey('blocks.id'), nullable=False)

    courses = db.relationship('Course', backref='classroom', lazy=True)

# ----------------------
# Program Model
# ----------------------
class Program(db.Model):
    __tablename__ = "programs"

    id = db.Column(db.Integer, primary_key=True)
    program_code = db.Column(db.String(20), unique=True, nullable=False)
    program_name = db.Column(db.String(100), nullable=False)

    students = db.relationship("Student", backref="program", lazy=True)
    faculty_members = db.relationship("Faculty", backref="program", lazy=True)

    def __repr__(self):
        return f"<Program {self.program_code}>"

# ----------------------
# Faculty Model
# ----------------------
class Faculty(db.Model):
    __tablename__ = "faculty"

    id = db.Column(db.Integer, primary_key=True)

    teacher_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    program_id = db.Column(db.Integer, db.ForeignKey('programs.id'), nullable=False)
    courses = db.relationship('Course', backref='faculty', lazy=True)

    def __repr__(self):
        return f"<Faculty {self.teacher_id}>"


# ----------------------
# Course Model
# ----------------------
class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    credits = db.Column(db.Integer, nullable=False)

    program_id = db.Column(
        db.Integer,
        db.ForeignKey('programs.id'),
        nullable=False
    )

    faculty_id = db.Column(
        db.Integer,
        db.ForeignKey('faculty.id'),
        nullable=False
    )

    classroom_id = db.Column(
        db.Integer,
        db.ForeignKey('classrooms.id'),
        nullable=False
    )

    students = db.relationship('Student', backref='course', lazy=True)


# ----------------------
# Student Model
# ----------------------
class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    program_id = db.Column(db.Integer, db.ForeignKey('programs.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)

    def __repr__(self):
        return f"<Student {self.student_id}>"
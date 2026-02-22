# Campus-Resources-Management-System
A full-featured University Management System (UMS) built with Flask, MySQL, and Bootstrap. Includes role-based authentication, program-based course filtering, faculty &amp; student management, and real-time analytics dashboard.

# 🎓 University Management System (UMS)

A production-style **University Management System** built using **Flask, MySQL, SQLAlchemy, and Bootstrap 5**.

This system simulates a real-world academic ERP with structured program hierarchy, relational integrity, role-based dashboards, dynamic filtering, and analytics insights.

---

## 🚀 Features

### 🔐 Authentication
- Admin login system
- Secure session handling
- Role-based dashboard access
- Protected routes using Flask-Login

---

### 🏫 Academic Structure

The system follows a realistic university hierarchy:

Program  
├── Faculty  
├── Course  
└── Student  

This ensures clean relational mapping and database normalization.

---

## 📦 Modules Implemented

### 🧱 Block Management
- Add / View academic blocks
- Block-to-classroom relationship

### 🏫 Classroom Management
- Add classrooms with capacity
- Linked to blocks

### 🎓 Program Management
- Create academic programs (BTech-CSE, BBA, etc.)
- Unique program codes
- Program-based student and faculty mapping

### 👨‍🏫 Faculty Management
- University-issued Teacher IDs
- Assigned to programs
- Linked to courses

### 📖 Course Management
- Courses linked to:
  - Program
  - Faculty
  - Classroom
- Strict foreign key constraints
- Program-based filtering support

### 🎓 Student Management
- Auto-generated Student IDs (Format: LPUYYYY###)
- Linked to:
  - Program
  - Course
- Dynamic course dropdown filtered by selected program (AJAX)

---

## 📊 Analytics Dashboard

Admin analytics include:

- Total Programs
- Total Faculty
- Total Students
- Total Courses
- Students per Program
- Courses per Program

Live database aggregation using SQLAlchemy group queries.

---

## 💡 Advanced Features

- Program-based course filtering using AJAX
- Strict relational database design
- Active navbar highlighting
- Clean modular route structure
- Foreign key integrity enforcement
- Production-style schema architecture

---

## 🛠 Tech Stack

- **Backend:** Flask
- **Database:** MySQL
- **ORM:** SQLAlchemy
- **Migrations:** Flask-Migrate (Alembic)
- **Frontend:** Bootstrap 5
- **Templating:** Jinja2
- **Authentication:** Flask-Login
- **AJAX:** Fetch API (Vanilla JavaScript)

---

## 🗂 Project Structure

```
campus_management/
│
├── app/
│   ├── models.py
│   ├── routes/
│   │   ├── admin.py
│   │   ├── student.py
│   │   ├── faculty.py
│   │   └── auth.py
│   ├── templates/
│   └── static/
│
├── migrations/
├── config.py
└── run.py
```

---

## 🧠 Database Relationships

- Program → Students (One-to-Many)
- Program → Faculty (One-to-Many)
- Program → Courses (One-to-Many)
- Course → Students (One-to-Many)
- Faculty → Courses (One-to-Many)
- Block → Classrooms (One-to-Many)

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone <your-repository-url>
cd campus_management
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Database

Update your MySQL credentials in `config.py`.

### 5️⃣ Run Migrations

```bash
flask db upgrade
```

### 6️⃣ Run Server

```bash
flask run
```

---

## 📈 Future Enhancements

- Enrollment Module (Many-to-Many Student-Course)
- Attendance Tracking
- Faculty Workload Analytics
- Chart.js Interactive Dashboard
- Semester System
- Role-based Permission Levels
- AI-powered Insights Module

---

## 🏆 Learning Outcomes

This project demonstrates:

- Database normalization
- Foreign key constraints
- RESTful routing
- AJAX integration
- Role-based authentication
- Aggregation queries
- Real-world ERP structuring
- Scalable backend architecture

---

## 👨‍💻 Author

**Harsh Kumar**  
Computer Science Student  
Backend & Systems Development Enthusiast

---

## 📌 Resume-Ready Summary

Built a full-stack University Management System with relational database design, dynamic program-based filtering, and analytics dashboard using Flask and MySQL.

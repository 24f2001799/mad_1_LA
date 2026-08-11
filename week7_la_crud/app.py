from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///week7_database.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Models

class Student(db.Model):
    __tablename__ = "student"

    student_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    roll_number = db.Column(db.String(), unique=True, nullable=False)
    first_name = db.Column(db.String(), nullable=False)
    last_name = db.Column(db.String())

    enrollments = db.relationship(
        "Enrollment",
        back_populates="student",
        cascade="all, delete-orphan"
    )


class Course(db.Model):
    __tablename__ = "course"

    course_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    course_code = db.Column(db.String(), unique=True, nullable=False)
    course_name = db.Column(db.String(), nullable=False)
    course_description = db.Column(db.String())

    enrollments = db.relationship(
        "Enrollment",
        back_populates="course",
        cascade="all, delete-orphan"
    )


class Enrollment(db.Model):
    __tablename__ = "enrollments"

    enrollment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    estudent_id = db.Column(
        db.Integer,
        db.ForeignKey("student.student_id"),
        nullable=False
    )

    ecourse_id = db.Column(
        db.Integer,
        db.ForeignKey("course.course_id"),
        nullable=False
    )

    student = db.relationship(
        "Student",
        back_populates="enrollments"
    )

    course = db.relationship(
        "Course",
        back_populates="enrollments"
    )

# Routes

@app.route("/")
def index():
    students = Student.query.all()
    return render_template(
        "index.html",
        students=students
    )

@app.route("/student/create")
def create_student():
    return render_template("create_student.html")

@app.route("/student/create", methods=["POST"])
def create_student_post():

    roll = request.form["roll"]
    fname = request.form["f_name"]
    lname = request.form["l_name"]

    existing = Student.query.filter_by(
        roll_number=roll
    ).first()

    if existing:
        return render_template(
            "student_error.html",
            message="Student already exists."
        )

    student = Student(
        roll_number=roll,
        first_name=fname,
        last_name=lname
    )

    db.session.add(student)
    db.session.commit()

    return redirect("/")

@app.route("/student/<int:student_id>")
def student_details(student_id):
    student = Student.query.get_or_404(student_id)

    enrollments = Enrollment.query.filter_by(
        estudent_id=student_id
    ).all()

    return render_template(
        "student_details.html",
        student=student,
        enrollments=enrollments
    )

@app.route("/student/<int:student_id>/update")
def update_student(student_id):
    student = Student.query.get_or_404(student_id)

    courses = Course.query.all()

    return render_template(
        "update_student.html",
        student=student,
        courses=courses
    )

@app.route("/student/<int:student_id>/update", methods=["POST"])
def update_student_post(student_id):

    student = Student.query.get_or_404(student_id)

    student.first_name = request.form["f_name"]
    student.last_name = request.form["l_name"]

    course_id = request.form.get("course")

    if course_id:
        existing = Enrollment.query.filter_by(
            estudent_id=student_id,
            ecourse_id=course_id
        ).first()

        if existing is None:
            db.session.add(
                Enrollment(
                    estudent_id=student_id,
                    ecourse_id=course_id
                )
            )

    db.session.commit()

    return redirect("/")

@app.route("/student/<int:student_id>/delete")
def delete_student(student_id):

    student = Student.query.get_or_404(student_id)

    db.session.delete(student)
    db.session.commit()

    return redirect("/")

@app.route("/student/<int:student_id>/withdraw/<int:course_id>")
def withdraw(student_id, course_id):

    enrollment = Enrollment.query.filter_by(
        estudent_id=student_id,
        ecourse_id=course_id
    ).first()

    if enrollment:
        db.session.delete(enrollment)
        db.session.commit()

    return redirect("/")

@app.route("/courses")
def courses():

    all_courses = Course.query.all()

    return render_template(
        "courses.html",
        courses=all_courses
    )

@app.route("/course/create")
def create_course():
    return render_template("create_course.html")

@app.route("/course/create", methods=["POST"])
def create_course_post():

    code = request.form["code"]
    name = request.form["c_name"]
    desc = request.form["desc"]

    existing = Course.query.filter_by(
        course_code=code
    ).first()

    if existing:
        return render_template(
            "course_error.html",
            message="Course already exists."
        )

    course = Course(
        course_code=code,
        course_name=name,
        course_description=desc
    )

    db.session.add(course)
    db.session.commit()

    return redirect("/courses")

@app.route("/course/<int:course_id>")
def course_details(course_id):

    course = Course.query.get_or_404(course_id)

    enrollments = Enrollment.query.filter_by(
        ecourse_id=course_id
    ).all()

    return render_template(
        "course_details.html",
        course=course,
        enrollments=enrollments
    )

@app.route("/course/<int:course_id>/update")
def update_course(course_id):

    course = Course.query.get_or_404(course_id)

    return render_template(
        "update_course.html",
        course=course
    )

@app.route("/course/<int:course_id>/update", methods=["POST"])
def update_course_post(course_id):

    course = Course.query.get_or_404(course_id)

    course.course_name = request.form["c_name"]
    course.course_description = request.form["desc"]

    db.session.commit()

    return redirect("/courses")

@app.route("/course/<int:course_id>/delete")
def delete_course(course_id):

    course = Course.query.get_or_404(course_id)

    db.session.delete(course)
    db.session.commit()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
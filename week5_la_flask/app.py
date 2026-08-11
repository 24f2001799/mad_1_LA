from flask import *
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Student(db.Model):
    __tablename__="student"
    student_id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    roll_number = db.Column(
        db.String(50),
        unique=True,nullable=False
    )
    first_name = db.Column(
        db.String(50),
        nullable=False
    )
    last_name = db.Column(
        db.String(50)
    )
    enrollments = db.relationship(
        "Enrollment",
        backref="student",
        cascade="all, delete-orphan"
    )

class Course(db.Model):

    __tablename__ = "course"

    course_id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    course_code = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    course_name = db.Column(
        db.String(50),
        nullable=False
    )

    course_description = db.Column(
        db.String(50)
    )
    enrollments = db.relationship(
        "Enrollment",
        backref="course"
    )

class Enrollment(db.Model):

    __tablename__ = "enrollments"

    enrollment_id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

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


@app.route("/")
def index():
    students = Student.query.all()

    return render_template(
        "index.html",
        students=students
    )




@app.route("/student/create", methods=["GET", "POST"])
def create_student():

    if request.method == "GET":
        return render_template("create_student.html")

    elif request.method=="POST":
        roll = request.form["roll"]

        first_name = request.form["f_name"]

        last_name = request.form["l_name"]

        courses = request.form.getlist("courses")

        student = Student.query.filter_by(
            roll_number=roll
        ).first()

        if student:

            return render_template(
                "already_exists.html"
            )

        student = Student(

            roll_number=roll,

            first_name=first_name,

            last_name=last_name

        )

        db.session.add(student)

        db.session.commit()

        for course in courses:

            course_id = int(course.split("_")[1])

            enrollment = Enrollment(

                estudent_id=student.student_id,

                ecourse_id=course_id

            )

            db.session.add(enrollment)

        db.session.commit()

        return redirect(url_for("index"))


    
@app.route("/student/<int:student_id>/update", methods=["GET", "POST"])
def update_student(student_id):

    student = Student.query.get_or_404(student_id)

    if request.method == "GET":

        enrolled_courses = []

        for enrollment in student.enrollments:
            enrolled_courses.append(enrollment.ecourse_id)

        return render_template(
            "update_student.html",
            student=student,
            enrolled_courses=enrolled_courses
        )

    elif request.method == "POST":

        student.first_name = request.form["f_name"]
        student.last_name = request.form["l_name"]

        courses = request.form.getlist("courses")

        Enrollment.query.filter_by(
            estudent_id=student.student_id
        ).delete()

        for course in courses:

            course_id = int(course.split("_")[1])

            enrollment = Enrollment(
                estudent_id=student.student_id,
                ecourse_id=course_id
            )

            db.session.add(enrollment)

        db.session.commit()

        return redirect(url_for("index"))


    

@app.route("/student/<int:student_id>/delete")
def delete_student(student_id):

    student = Student.query.get_or_404(student_id)

    Enrollment.query.filter_by(
        estudent_id=student.student_id
    ).delete()

    db.session.delete(student)

    db.session.commit()

    return redirect(url_for("index"))




@app.route("/student/<int:student_id>")
def student_details(student_id):

    student = Student.query.get_or_404(student_id)

    enrollments = Enrollment.query.filter_by(
        estudent_id=student.student_id
    ).all()

    return render_template(
        "student_details.html",
        student=student,
        enrollments=enrollments
    )


if __name__ == "__main__":
    app.run(debug=True)

    
import csv
import matplotlib.pyplot as plt
from flask import Flask, render_template, request

app = Flask(__name__)
records = []

with open("data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        normalized = {k.strip().lower(): v for k, v in row.items()}

        records.append({
            "student_id": int(normalized["student id"]),
            "course_id": int(normalized["course id"]),
            "marks": int(normalized["marks"])
        })

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html")
    
    selected = request.form.get("ID")
    value = request.form.get("id_value")

    try:
        value = int(value)
    except (ValueError, TypeError):
        return render_template("error.html")
    
    if selected == "student_id":

        student_records = []

        for record in records:
            if record["student_id"] == value:
                student_records.append(record)

        if not student_records:
            return render_template("error.html")
            
        total = 0

        for record in student_records:
            total += record["marks"]

        return render_template("student.html", rows=student_records, total=total)
    
    elif selected == "course_id":

        course_marks = []

        for rec in records:
            if rec["course_id"] == value:
                course_marks.append(rec["marks"])

        if not course_marks:
            return render_template("error.html")
        
        avg = round(sum(course_marks) / len(course_marks), 1)
        maxm = max(course_marks)

        plt.figure()
        plt.hist(course_marks)
        plt.xlabel("Marks")
        plt.ylabel("Frequency")
        plt.savefig("static/histogram.png")
        plt.close()

        return render_template("course.html", average=avg, maximum=maxm)

if __name__ == "__main__":
    app.run(debug=True)
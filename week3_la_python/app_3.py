import csv
import sys
import matplotlib.pyplot as plt


# read csv
def read_csv():

    data = []
    file = open("data.csv")
    reader = csv.reader(file)
    next(reader)  # skip header

    for row in reader:
        data.append(row)

    file.close()
    return data


# error page
def error_page():

    file = open("output.html", "w")

    file.write("""
<!DOCTYPE html>
<html>
<head>
    <title>Error</title>
</head>
<body>

<h1>Wrong Inputs</h1>
<p>Something went wrong</p>

</body>
</html>
""")

    file.close()


# student details
def student_details(student_id, data):

    rec1 = []

    # check student id
    for i in data:
        if i[0] == student_id:
            rec1.append(i)

    if len(rec1) == 0:
        error_page()
        return

    # total marks
    total = 0

    for i in rec1:
        total = total + int(i[2])

    # write html
    file = open("output.html", "w")

    file.write("""
<!DOCTYPE html>
<html>
<head>
    <title>Student Details</title>
</head>
<body>

<h1>Student Details</h1>

<table border="1">
<tr>
    <th>Student ID</th>
    <th>Course ID</th>
    <th>Marks</th>
</tr>
""")

    # print records
    for i in rec1:
        file.write(f"""
<tr>
    <td>{i[0]}</td>
    <td>{i[1]}</td>
    <td>{i[2]}</td>
</tr>
""")

    file.write(f"""
<tr>
    <td colspan="2">Total Marks</td>
    <td>{total}</td>
</tr>

</table>

</body>
</html>
""")

    file.close()


# course details
def course_details(course_id, data):

    rec2 = []

    # check course id
    for i in data:
        if i[1] == course_id:
            rec2.append(i)

    if len(rec2) == 0:
        error_page()
        return

    # calc total and max
    total = 0
    mx = int(rec2[0][2])
    marks = []

    for i in rec2:
        total = total + int(i[2])

        if int(i[2]) > mx:
            mx = int(i[2])

        marks.append(int(i[2]))

    avg = total / len(rec2)

    # make graph
    plt.figure(figsize=(4, 4))
    plt.hist(marks)
    plt.xlabel("Marks")
    plt.ylabel("Frequency")
    plt.savefig("histogram.png")
    plt.close()

    # write html
    file = open("output.html", "w")

    file.write(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Course Details</title>
</head>
<body>

<h1>Course Details</h1>

<table border="1">
<tr>
    <th>Average Marks</th>
    <th>Maximum Marks</th>
</tr>

<tr>
    <td>{avg}</td>
    <td>{mx}</td>
</tr>

</table>

<br>

<img src="histogram.png" alt="Histogram">

</body>
</html>
""")

    file.close()


# main
def main():

    if len(sys.argv) != 3:
        error_page()
        return

    option = sys.argv[1]
    value = sys.argv[2]

    data = read_csv()

    if option == "-s":
        student_details(value, data)

    elif option == "-c":
        course_details(value, data)

    else:
        error_page()


if __name__ == "__main__":
    main()


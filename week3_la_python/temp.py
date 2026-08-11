import csv
import sys
import matplotlib.pyplot as plt


# read csv
def read_csv():

    data = []

    file = open("data.csv", "r")

    reader = csv.reader(file)

    next(reader)      # skip header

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
    

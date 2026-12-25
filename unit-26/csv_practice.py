import csv

fieldnames = ["Name", "Age", "Course"]

with open("students.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"Name": "Alice", "Age": 22, "Course": "Python"})
    writer.writerow({"Name": "Kelvin", "Age": 34, "Course": "English"})
    writer.writerow({"Name": "Mimi", "Age": 18, "Course": "Education"})
    writer.writerow({"Name": "Johnathan", "Age": 26, "Course": "Political science"})

with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old and studies {row['Course']}.")

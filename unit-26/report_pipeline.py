students = [
        {"name": "Mary Godwin", "country": "Senegal", "score": 88, "grade": "A"},
        {"name": "Wanjiku Kamau", "country": "Kenya", "score": 76, "grade": "B"},
        {"name": "Jean Niyonzima", "country": "Rwanda", "score": 58, "grade": "C"},
        {"name": "Aline Uwimana", "country": "Uganda", "score": 39, "grade": "F"},
]

with open("students_source.txt", "w") as file:
    for student in students:
        file.write(f"{student['name']}, {student['country']}, {student['score']}, {student['grade']}\n")

with open("students_source.txt", "r") as file:
    lines = file.readlines()

processed_lines =[]
for number, line in enumerate(lines, 1):
    cleaned_line = line.strip()
    processed_lines.append(f"{number}. {cleaned_line}")

with open("student_report.txt", "w") as file:
    file.write("STUDENT REPORT\n")
    file.write("==================\n")
    for item in processed_lines:
        file.write(item + "\n")

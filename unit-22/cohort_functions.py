def get_grade(score):
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 50:
        return "C"
    else:
        return "F"

def get_remark(grade):
    remarks = {
        "A": "Distinction - Excellent result.",
        "B": "Very good - impressive grade.",
        "C": "Credit - Satisfactory.",
        "F": "Fail - carry over.",
    }

    return remarks.get(grade, "Unknown grade.")

def print_result(name, score):
    grade = get_grade(score)
    remark = get_remark(grade)

    print(f"{name} - Score: {score}, Grade: {grade}")
    print(remark)

students = [
    ("Mary Christopher", 25),
    ("Josh jackson", 89),
    ("fredrick adebayo", 65),
    ("Anita godwin", 78)
]

for name, score in students:
    print_result(name, score)


    

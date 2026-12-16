def get_grade(score):
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >+ 65:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

# The returned value can be stored and used
grade = get_grade(100)
grade = get_grade(90)
print(f"Score 100 -> Grade: {grade}")
print(f"Score 90 -> Grade: {grade}")

# Or passed directly to another function
print(f"Score 45 -> Grade: {get_grade(40)}")

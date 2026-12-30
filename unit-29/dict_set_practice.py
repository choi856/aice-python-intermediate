names = ["Amara", "Brenda", "Cumsy", "David", "adaro", "cindy"]
scores = [85, 60, 70, 56, 45, 90]

# create a dictionary using zip() and dictionary comprehension
student_score = {name: score for name, score in zip(names, scores)}

# create a list containing duplicate first letters
first_letters = [name[0] for name in names]

# Extract unique first letters usimg set comprehension
unique_letters = {name[0] for name in names}

print("Student scores:", student_score)
print("First letters:", first_letters)
print("Unique first letters:", unique_letters)

numbers = [2, 4, 6, 8, 10, 12, 14, 16]

squares = [numbers * numbers for numbers in numbers]

filtered_numbers = [number for number in numbers if number > 8]

print("Squared numbers:", squares)
print("Filtered_numbers:", filtered_numbers)

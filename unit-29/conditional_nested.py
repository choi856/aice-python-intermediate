scores = [85, 45, 72, 30, 60, 85, 60]

# lebel each score as pass or fail 
results =["Pass" if score >= 50  else "Fail" for score in scores]

# create a nested list
numbers = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
]

#Flatten the nested list 
flattened_numbers = [number for row in numbers for number in row]

print("Scores:", scores)
print("Results:", results)
print("Original nested list:", numbers)
print("Flattened list:", flattened_numbers)

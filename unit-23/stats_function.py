def analyse(numbers):
    smallest = min(numbers)
    largest = max(numbers)
    average = sum(numbers) / len(numbers)

    return smallest, largest, average

numbers = [5, 10, 15, 20, 25, 30]
smallest, largest, average = analyse(numbers)

print("Minimum:", smallest)
print("Maximum:", largest)
print("Average:", average)

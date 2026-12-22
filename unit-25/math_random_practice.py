import math
import random

print("Square root of 25:", math.sqrt(25))
print("Ceiling of 2.4:", math.ceil(4.2))
print("Value of pi:", math.pi)
print("Random integer:", random.randint(5, 15))

fruits = ["grapes", "oranges", "pineapples"]
print("Random fruit:", random.choice(fruits))

numbers = [9, 6, 8, 1, 4]
random.shuffle(numbers)
print("Shuffled numbers:", numbers)

def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age: "))

            if age < 1 or age > 120:
                print("Age must be between 1 and 120.")
            else:
                print("Valid age:", age)
                break
        except ValueError:
            print("Invalid input. Please enter a number.")

get_valid_age()

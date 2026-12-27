def convert_number(value): 
    try:
        number = int(value)
    except ValueError:
        return "Invalid input. Please enter a whole number."
    else:
        return f"Conversion successful: {number}"
    finally:
        print("Conversion attempt completed.")

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return "Age accepted."

try:
    print(convert_number("25"))
    print(validate_age(25))
    print(validate_age(-5))
except ValueError as error:
    print("Error:", error)

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    return result

def safe_convert(value):
    try:
        result = int(value)
    except ValueError:
        return "Error: Invalid vallue. Please enter a number."
    return result

def safe_list_access(items, index):
    try:
        result = items[index]
    except IndexError:
        return "Error: List index does not exist."
    return result

print("Division success:", safe_divide(10, 2))
print("Division failure:", safe_divide(10, 0))

print("Conversion success:", safe_convert("25"))
print("Conversion failure:", safe_convert("hello"))

print("List access success:", safe_list_access(["Apple", "Mango", "Orange"], 1))
print("List access failure:", safe_list_access(["Apple", "Mango", "Orange"], 15))


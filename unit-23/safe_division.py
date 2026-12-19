def safe_divide(a, b):
    if b == 0:
        return None, "Cannot divide by Zero"

    result = a / b
    return result, None

# Testing valid division
result, error = safe_divide(30, 5)
print("Valid division:", result)
print("Error:", error)

# Testing invalid division
result, error = safe_divide(20, 0)
print("Invalid division:", result)
print("Error:", error)

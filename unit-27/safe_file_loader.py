def load_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
    except FileNotFoundError:
        print("Error: File not found.")
    else:
        print("File loaded successfully.")
        print("File content:")
        print(content)

load_file("else_finally_raise.py")

print("--------------")

load_file("missing_file.txt")

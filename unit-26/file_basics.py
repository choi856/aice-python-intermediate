with open("my_notes.txt", "w") as file:
    file.write("Alice\n")
    file.write("Brian\n")
    file.write("Amanda\n")
    file.write("Favour\n")
    file.write("John\n")

with open("my_notes.txt", "r") as file:
    lines = file.readlines()
    for i, line in enumerate(lines, 1):
        print(f"{i}. {line.strip()}")

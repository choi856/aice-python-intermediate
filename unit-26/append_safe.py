import os

with open("records.txt", "w") as file:
    file.write("Record 1: Alice\n")
    file.write("Record 2: Brian\n")
    file.write("Record 3: Amanda\n")

with open("records.txt", "a") as file:
    file.write("Record 4: blessing\n")
    file.write("Record 5: divine\n")

if os.path.exists("records.txt"):
    with open("records.txt", "r") as file:
        records = file.readlines()
        for record in records:
            print(record.strip())

else:
    print("The file does not exist.")

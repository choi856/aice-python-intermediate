# This function demonstrate a local variable
def show_local():
    message = "I am choice by name and a student of AICE"
    print(message)

# This function demonstrate a global variable
course = "Python programming"

def show_global():
    print(course)

# Modifying a global variable
counter = 0

def increase_counter():
    global counter
    counter += 1
    print(counter)

# Calling out the functions
show_local()
show_global()

increase_counter()
increase_counter()
increase_counter()

try:
    students = {
        "sai": 90,
        "uma": 85,
        "moni": 95,
        "deva": 80
    }

    name = input("Enter student name: ")
    print("Marks:", students[name])

except KeyError:
    print("Student not found!")

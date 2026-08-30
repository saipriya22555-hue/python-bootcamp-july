
students = []


def add_students():
    ID = int(input("Enter the ID: "))
    Name = input("Enter the Name: ")
    Age = int(input("Enter the Age: "))
    Department = input("Enter the Department: ")

    student = {
        "ID": ID,
        "Name": Name,
        "Age": Age,
        "Department": Department
    }

    students.append(student)


def view_students():
    if students == []:
        print("No students found")
    else:
        for student in students:
            print(student["ID"],
                  student["Name"],
                  student["Age"],
                  student["Department"])


def search_students():
    if students == []:
        print("No students found")
    else:
        ID = int(input("Enter id: "))
        found = False

        for student in students:
            if ID == student["ID"]:
                print(student["ID"],
                      student["Name"],
                      student["Age"],
                      student["Department"])
                found = True

        if found == False:
            print("Student not found")


def update_students():
    if students == []:
        print("No students found")
    else:
        student_id = int(input("Enter ID to update: "))
        found = False

        for student in students:
            if student["ID"] == student_id:
                Name = input("Enter the name: ")
                Age = int(input("Enter the age: "))
                Department = input("Enter the department: ")

                found = True
                student["Name"] = Name
                student["Age"] = Age
                student["Department"] = Department

        if found == False:
            print("Student not found")


def delete_students():
    if students == []:
        print("No students found")
    else:
        student_id = int(input("Enter ID to delete: "))
        found = False

        for student in students:
            if student["ID"] == student_id:
                students.remove(student)
                found = True
                print("Student deleted successfully")

        if found == False:
            print("Student not found")


def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write("ID: " + str(student["ID"]) + "\n")
            file.write("Name: " + student["Name"] + "\n")
            file.write("Age: " + str(student["Age"]) + "\n")
            file.write("Department: " + student["Department"] + "\n\n")


while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Save Students")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_students()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_students()
    elif choice == "4":
        update_students()
    elif choice == "5":
        delete_students()
    elif choice == "6":
        save_students()
    elif choice == "7":
        break
    else:
        print("Invalid choice")

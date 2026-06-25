def read_file():
    try:
        with open("students.txt", "r") as file:
            data = file.readlines()
            return data

    except FileNotFoundError:
        print("File Not Found")
        return []
def display_records():
    records = read_file()

    print("\nStudent Records")
    print("-" * 30)

    for record in records:
        print(record.strip())
def search_student():
    roll = input("Enter Roll Number: ")

    records = read_file()

    for record in records:
        data = record.strip().split(",")

        if data[0] == roll:
            print("\nStudent Found")
            print("Roll No:", data[0])
            print("Name:", data[1])
            print("Marks:", data[2])
            return

    print("Student Not Found")
def calculate_average():
    records = read_file()

    total = 0
    count = 0

    for record in records:
        data = record.strip().split(",")
        if len(data) < 3:
            continue

        try:
            marks = int(data[2])
        except ValueError:
            continue

        total += marks
        count += 1

    if count == 0:
        print("No valid student records available to calculate average.")
        return

    average = total // count
    print("Average Marks =", average)
def sort_students():
    records = read_file()

    students = []

    for record in records:
        roll, name, marks = record.strip().split(",")

        students.append([roll, name, int(marks)])

    students.sort(key=lambda x: x[2], reverse=True)

    print("\nSorted Student List")

    for student in students:
        print(student)
def save_result():
    records = read_file()

    with open("result.txt", "w") as file:

        file.write("Processed Student Records\n")
        file.write("-" * 30 + "\n")

        for record in records:
            file.write(record)

    print("Data Saved Successfully")
while True:

    print("\n===== FILE HANDLING SYSTEM =====")
    print("1. Display Records")
    print("2. Search Student")
    print("3. Calculate Average")
    print("4. Sort Students")
    print("5. Save To Result File")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        display_records()

    elif choice == "2":
        search_student()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        sort_students()

    elif choice == "5":
        save_result()

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

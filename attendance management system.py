
students = []

# Add Student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Present": 0,
        "Total": 0
    }

    students.append(student)
    print("\nStudent Added Successfully!")

# Mark Attendance
def mark_attendance():
    roll = input("Enter Roll Number: ")

    for student in students:
        if student["Roll"] == roll:
            status = input("Present or Absent (P/A): ").upper()

            student["Total"] += 1

            if status == "P":
                student["Present"] += 1

            print("Attendance Marked Successfully!")
            return

    print("Student Not Found!")

# View Attendance
def view_attendance():
    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    print("\n========== ATTENDANCE REPORT ==========")

    for student in students:
        print("-------------------------------------")
        print("Roll No :", student["Roll"])
        print("Name    :", student["Name"])
        print("Present :", student["Present"])
        print("Total   :", student["Total"])

# Attendance Percentage
def attendance_percentage():
    roll = input("Enter Roll Number: ")

    for student in students:
        if student["Roll"] == roll:

            if student["Total"] == 0:
                print("No Attendance Recorded!")
            else:
                percent = (student["Present"] / student["Total"]) * 100
                print("Attendance Percentage = {:.2f}%".format(percent))
            return

    print("Student Not Found!")

# Save Report
def save_report():

    file = open("attendance_report.txt", "w")

    file.write("========== ATTENDANCE REPORT ==========\n\n")

    for student in students:

        if student["Total"] == 0:
            percent = 0
        else:
            percent = (student["Present"] / student["Total"]) * 100

        file.write("Roll No : " + student["Roll"] + "\n")
        file.write("Name    : " + student["Name"] + "\n")
        file.write("Present : " + str(student["Present"]) + "\n")
        file.write("Total   : " + str(student["Total"]) + "\n")
        file.write("Percentage : {:.2f}%\n".format(percent))
        file.write("---------------------------------\n")

    file.close()

    print("\nAttendance Report Saved Successfully!")

# Main Menu
while True:

    print("\n========== ATTENDANCE MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Attendance Percentage")
    print("5. Save Report")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        mark_attendance()

    elif choice == "3":
        view_attendance()

    elif choice == "4":
        attendance_percentage()

    elif choice == "5":
        save_report()

    elif choice == "6":
        print("\nThank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
#STUDENT MANAGEMENT SYSTEM

file_name="student.txt"

def data_students():
    students = []

    try:
        file = open(file_name, "r")

        for line in file:
            data = line.strip().split(",")

            if len(data) == 5:
                student = {
                    "name": data[0],
                    "roll": data[1],
                    "marks_math": float(data[2]),
                    "marks_science": float(data[3]),
                    "marks_IP": float(data[4])
                }

                students.append(student)

        file.close()

    except FileNotFoundError:
        print("No previous records found. Starting fresh.")

    return students

def save_students(students):
   with open(file_name, "w") as file:
       for student in students:
            file.write(
                student["name"] + "," +student["roll"] + "," +str(student["marks_math"]) +str(student["marks_science"]) +str(student["marks_IP"]) + "\n"
                )

def add_students(students):
    name = input("Enter student name:")
    roll_no = input("Enter roll number:")
    if name == "" or roll_no == "":
        print("Name and roll number cannot be empty!")
        return

    for student in students:
        if student["roll"] == roll_no:
            print("Roll number already exists!")
            return

    try:
        marks_M = float(input("Enter marks of MATHEMATICS: "))
        marks_S = float(input("Enter marks of SCIENCE: "))
        marks_IP = float(input("Enter marks of IP: "))

        if marks_M < 0 or marks_M > 100:
            print("Marks must be between 0 and 100! error in mathematics marks")
            return
        if marks_S < 0 or marks_S > 100:
            print("Marks must be between 0 and 100! error in science marks")
            return
        if marks_IP < 0 or marks_IP > 100:
            print("Marks must be between 0 and 100! error in IP marks")
            return

    except ValueError:
        print("Please enter valid numeric marks!")
        return
    
    student = {"name": name,"roll": roll_no,"marks_math": marks_M,"marks_science": marks_S,"marks_IP": marks_IP}
    students.append(student)
    save_students(students)

    print("Student added successfully!")

def display_students(students):

    if len(students) == 0:
        print("No student records available.")
        return
    
    print("\n---- STUDENT RECORDS ----")

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks of Mathematics:", student["marks_math"])
        print("Marks of Science:", student["marks_science"])
        print("Marks of IP:", student["marks_IP"])
        print("---x---x---x---x---")

def search_students(students):
    roll = input("Enter roll no. of student:")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks of Mathematics:", student["marks_math"])
            print("Marks of Science:", student["marks_science"])
            print("Marks of IP:", student["marks_IP"])
            return
    print("student not found...")

def avg_marks(students):
    roll = input("Enter roll no. of student:")
    
    if len(students)==0:
        print("No record is stored.")
        return
    for student in students:
        if student["roll"] == roll:
            total= student["marks_math"]+student["marks_science"]+student["marks_IP"]
            break
        
    average=total/3

    print("Average marks:",average)

def main():
    students= data_students()

    while True:

        print("\n-----> STUDENT MANAGEMENT SYSTEM <-----")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by roll number")
        print("4. Calculate average marks")
        print("5. Exit")

        choice= int(input("ENTER YOUR CHOICE:"))

        if choice==1:
            add_students(students)
        elif choice==2:
            display_students(students)
        elif choice==3:
            search_students(students)
        elif choice==4:
            avg_marks(students)
        elif choice==5:
            print("Exiting system...")
            break

        else:
            print("Enter valid input choice!!")
            continue


main()

        
        
    

    



            
    

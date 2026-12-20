# Write text to a file and then read it back.
print("---Exercise-1---\n")

file = open("infile.txt", "w")

file.write("Hello! I am learning Python.")
file.close()

file = open("infile.txt", "r")
content = file.read()

print(content)
file.close()

#Save a student's name and marks in a file, then display the saved data.
print("---Exercise-2---\n")

name = input("enter student name: ")
marks = input("enter marks: ")

with open("student.txt", "w") as file:
    file.write("student Name: " + name + "\n")
    file.write("marks: " + marks + "\n")

with open("student.txt", "r") as file:
    data = file.read()

    print("\nsaved student information:")
    print(data)

# Use try-except to handle invalid numeric input without crashing.
print("---Exercise-3---\n")
while True:

    try:
        marks = int(input("enter marks: "))
        break

    except ValueError:
        print("invalid input. please enter a number.")

print("marks:", marks)

#Make sure your program handles a missing or empty data file.
print("---Exercise-4---\n")

try:
    with open("trial.txt", "r") as file:
        data = file.read()

        if data.strip() == "":
            print("the file is empty.")

        else:
            print("student information:")
            print(data)

except FileNotFoundError:

    print("student data file not found.")

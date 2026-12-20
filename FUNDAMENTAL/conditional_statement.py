#EVEN or ODD
print("---Exercise-1---\n")
a=int(input("Enter number:"))
if a%2==0:
    print("Even Number!!")
else:
    print("Odd Number")
print("\n")

#Grade calculator
print("---Exercise-2---\n")

marks=float(input("Enter marks scored[0-100]:"))

print("\n\tGRADE RANGE\t\n")
print("90-100:\tA\n80-90:\tB\n70-80:\tC\n60-70:\tD\n40-60:\tE\n0-40:\tF\n\n")

if marks<=100 or marks>=90:
    print("Grade: A")
elif marks<=90 or marks>=80:
    print("Grade: B")
elif marks<=80 or marks>=70:
    print("Grade: C")
elif marks<=70 or marks>=60:
    print("Grade: D")
elif marks<=60 or marks>=40:
    print("Grade: E")
elif marks<=40 or marks>=0:
    print("Grade: F")
else:
    print("Inalid marks entered")
print("\n")

#leap year
print("---Exercise-3---\n")

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")

#calculator
print("---Exercise-4---\n")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice: ")

if choice == "1":
    print("Result:", a + b)
elif choice == "2":
    print("Result:", a - b)
elif choice == "3":
    print("Result:", a * b)
elif choice == "4":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero!")

else:
    print("Invalid choice")


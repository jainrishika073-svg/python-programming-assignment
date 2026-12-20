#Write a function that returns the largest of three numbers.
print("---Exercise-1---\n")
def largest(a,b,c):
    large=0
    if a>b:
        large=a
    else:
        large=b
    if c>large:
        large=c
    return large

x = int(input("Enter number 1: "))
y = int(input("Enter number 2: "))
z = int(input("Enter number 3: "))

answer = largest(x, y, z)

print("Largest number:", answer)
print("\n")

# Write a function to check whether a number is prime.
print("---Exercise-2---\n")
def prime(a):
    
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False
    return True

x = int(input("Enter number: "))
if prime(x):
    print("Prime number")
else:
    print("Not a prime number")

#Write a function that takes a list of marks and returns the average.
print("---Exercise-3---\n")

def avg(y):
    total = 0
    for i in x:
        total = total + i

    average = total / len(y)

    return average


x= int(input("enter how many marks need to be aaded:"))
marks=[]
for i in range(x):
    mark=float(input("enter mark:"))
    marks.append(mark)

print("Average marks:", avg(marks))
print("\n")

#Rewrite your calculator using separate functions for each operation.
print("---Exercise-4---\n")

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b==0:
        print("invalid input")
    else:
        return a/b

x = int(input("Enter number 1: "))
y = int(input("Enter number 2: "))

print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice: ")

if choice == "1":
    print("Result:",add(x,y))
elif choice == "2":
    print("Result:",sub(x,y))
elif choice == "3":
    print("Result:",multiply(x,y))
elif choice == "4":
    print("Result:",division(x,y))
else:
    print("Invalid choice")
    
            
        
            



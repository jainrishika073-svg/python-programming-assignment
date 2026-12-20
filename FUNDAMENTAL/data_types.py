#basic data type display: Exercise-1
print("---Exercise-1---\n")
name="rishika jain"
age=18
cgpa=9.5
is_student=True
print("data type of name variable:",type(name))
print("data type of age variable:",type(age))
print("data type of cgpa variable:",type(cgpa))
print("data type of is_student variable:",type(is_student))
print("\n")

#celsius to fahrenheit converter: Exercise-2
print("---Exercise-2---\n")
cel=float(input("enter the temperature in celsius:"))
far= (cel*9/5)+32
print("the temperature in fahrenheit(F):",far)
print("\n")

#calulating area and perimeter of rectangle: Exercise-3
print("---Exercise-3---\n")
a=float(input("eneter the length of rectangle:"))
b=float(input("eneter the breadth of rectangle:"))
area=a*b
peri=2*(a+b)
print("area of rectangle:",area)
print("perimeter of rectangle:",peri)
print("\n")

#comparison operators: Exercise-4
print("---Exercise-4---\n")
a=int(input("enter a:"))
b=int(input("enter b:"))
print("<Comparison Operators>\n")
print("a==b?-->",a==b)
print("a>b?-->",a>b)
print("a<b?-->",a<b)
print("a!=b?-->",a!=b)
print("a>=b?-->",a>=b)
print("a<=b?-->",a<=b)
print("\n")

print("<Logical Operators>\n")
print("a>=10 and b<=10?",a>=10 and b<=10)
print("a>=10 or b<=10?",a>=10 or b<=10)
absent = False
print("Is present:", not absent)
print("\n")





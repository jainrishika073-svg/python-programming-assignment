#Store five subject names in a list and display them one by one.
print("---Exercise-1---\n")
sub=["maths","english","IP","science","social studies"]
for i in sub:
    print(i)
print("\n")

#Take 5 marks as input and calculate the total, average, highest and lowest marks.
print("---Exercise-2---\n")

marks=[]
for i in range(5):
    mark=int(input("Enter marks:"))
    marks.append(mark)
    
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("\n")

#Create a dictionary containing a student's name, roll number and marks.
print("---Exercise-3---\n")
student = {
    "name": "Rahul",
    "roll_number": 25,
    "marks": 85
}
print(student["name"])
print(student["marks"])
print(student["roll_number"])
print("\n")

#Search for a name in a list and display whether it exists.
print("---Exercise-4---\n")
students = ["aman", "rahul", "priya", "riya", "ram"]
name = input("Enter name to search: ").lower()
if name in students:
    print("Name found")
else:
    print("Name not found")
print("\n")

#Count how many times each character appears in a string.
print("---Exercise-5---\n")
str=input("enter string:")
freq={}

for ch in str:
    if ch in freq:
        freq[ch] = freq[ch]+1
    else:
        freq[ch]=1

print (freq)
print("\n")






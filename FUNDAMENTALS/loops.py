# printing number from 1 to 100
print("---Exercise-1---\n")

print("number 1 to 100\n")

for i in range(1,101):
    print(i)
print("\n")

#printing tables
print("---Exercise-2---\n")
num=int(input("enter a number:"))

for i in range(1,11):
    print(num,'x',i,'=',num*i)
print("\n")

#sum of first n integer
print("---Exercise-3---\n")

num=int(input("enter a number:"))
x=0
for i in (1,num+1):
    x=x+i
print("Sum=",x)
print("\n")

#counting vowel in word
print("---Exercise-4---\n")
str=input("Enter the word:")
count=0
for ch in str:
    if ch in "aeiouAEIOU":
        count=count+1

print("number of vowels:",count)
print("\n")

#finding prime number
print("---Exercise-4---\n")


for num in range(2,101):
    flag=True
    if num ==2:
        print(num)
    else:
        for i in range(2,num):
            if num%i==0:
                flag=False
                break
            if flag:
                print(num)

print("\n")
            

    


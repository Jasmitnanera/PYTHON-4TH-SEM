# que1: a program that converts temperature from fahrenheit to celsius and vice versa

# print("1. Fahrenheit to Celsius")
# print("2. Celsius to Fahrenheit")

# choice=int(input("Enter your choice: "))

# temp=float(input("Enter the temperature: "))

# if (choice==1):
#     c=(temp-32)*5/9
#     print(c)
    
# elif(choice==2):
#     f=(temp*9/5)+32
#     print(f)
# else:
#     print("Invalid choice")

# que2: a program that calculates area and perimeter of rectangle

# length=float(input("length: "))
# breadth=float(input("breadth: "))

# area=length*breadth
# perimeter=2*(length+breadth)

# print(area)
# print(perimeter)

# # que3: a program that generates a random password of a specified length

# import random
# import string


# length=int(input("Enter the length: "))
# characters=string.ascii_letters+string.digits+string.punctuation
# password=""

# for i in range(length):
#     password+=random.choice(characters)

# print(password)

# #que4: a progarm that calculate the average of a list of numbers

# import numbers

# size=int(input("Enter Size:"))
# numbers=[0]*size
# for i in range(size):
#     numbers[i]=int(input("Enter number {}:".format(i+1)))

# total=0


# for num in numbers:
#     total+=num

# average=total/len(numbers)

# print(numbers)
# print(total)
# print(average)i

n=int(input("length: "))
total=0
for i in range(n):
    num=int(input("num: "))
    total+=num

average=total/n

print(total)
print(average)
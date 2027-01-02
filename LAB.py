#a program that converts temperature from fahrenheit to celsius and vice versa

print("1. Fahrenheit to Celsius")
print("2. Celsius to Fahrenheit")

choice=int(input("Enter your choice: "))

print("Enter the temperature: ")
f=float(input("Enter the temperature: "))

if (choice==1):
    c=(f-32)*5/9
    print(c)
    
elif(choice==2):
    f=(c*9/5)+32
    print(f)
else:
    print("Invalid choice")
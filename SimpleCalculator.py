print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")
print("Choose your option:")
option = int(input("Enter your option: "))

if(option in [1,2,3,4]):
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))

    if(option == 1):
        result = num1 + num2

    elif(option == 2):
        result = num1 - num2

    elif(option == 3):
        result = num1 * num2

    elif(option == 4):
        result = num1 // num2

else:
    print("Invalid option")

print("The result is {}".format(result))
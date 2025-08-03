print('Hello here is a simple calculator!')

num1= float(input("Enter your first number: "))
num2= float(input("Enter your Second number: "))
opperation = input("Enter the operation you want to perform (+, -, *, /): ")

if opperation == '+':
    result = num1 + num2

elif opperation == '-':
    result = num1 - num2

elif opperation == '*':
    result = num1 * num2

elif opperation == '/':
    if num2 != 0:
        result = num1 /num2
    else:
        result = "Error! Division by zero is not allowed."

else:
    result = "Invalid operation! Please enter +, -, *, or /."

print("The result is:", result)
print("Thank you for using the calculator!")
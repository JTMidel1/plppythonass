# My Basic Calculator Program

#Create a simple Python program that asks the user to input two numbers and a mathematical operation (addition, subtraction, multiplication, or division).
#Perform the operation based on the user's input and print the result.
#Example: If a user inputs 10, 5, and +, your program should display 10 + 5 = 15.


num_1 = int(input("Enter first number: ")) 
num_2 = int(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

if operation == '+':
    result = num_1 + num_2
elif operation == '-':
    result = num_1 - num_2 
elif operation == '*':
    result = num_1 * num_2  
elif operation == '/':
    if num_2 != 0:
        result = num_1 / num_2
    else:
        result = " Division by zero is not possible."
else:
    result = "Invalid Operation."

print(f"{num_1} {operation} {num_2} = {result}")

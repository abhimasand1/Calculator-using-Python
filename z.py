#Python program to create Simple Calculator

#Function to add two numbers
def add(num1,num2):
    return num1 + num2

#Function to subtract two numbers
def sub(num1,num2):
    return num1 - num2

#Function to multiply two numbers
def mul(num1,num2):
    return num1 * num2

#Function to divide two numbers
def div(num1,num2):
    return num1 / num2

#Function to find average of two numbers
def avg(num1,num2):
    return (num1 + num2)/2

#User Input
print("Please select an operation:\n " \
      "1.Addition\n" \
      "2.Subtraction\n" \
      "3.Multiplication\n" \
      "4.Division\n" \
      "5.Average\n")

select = int(input("Select a operation from 1,2,3,4,5: "))

number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
 
#Print Result
if select == 1:
    print(number1, "+",  number2, "=", add(number1,number2)) 
elif select == 2:
    print(number1, "-",  number2, "=", sub(number1,number2)) 
elif select == 3:
    print(number1, "*",  number2, "=", mul(number1,number2)) 
elif select == 4:
    print(number1, "/",  number2, "=", div(number1,number2)) 
elif select == 5:
    print("(", number1, "+",  number2, ")", "/", "2", "=", avg(number1,number2)) 
else:
    print("Invalid Operation")
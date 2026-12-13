##lets make a calulator in python
input1 = float(input("Enter first number: "))
input2 = float(input("Enter second number: "))
operation = input("Enter operation (add, subtract, multiply, divide): ")

if operation == "add":
    result = input1 + input2
elif operation == "subtract":
    result = input1 - input2
elif operation == "multiply":
    result = input1 * input2
elif operation == "divide":
    result = input1 / input2

print("Result:", result)

# Next Challenge program detects if odd and even numbers:
number = int(input("Enter a number: "))
if number % 2 == 0:
    print(number, "is an even number.")
else:
    print(number, "is an odd number.")

#challenge detecting if number is prime or not 
number = int(input("Enter a number to check if it is prime: "))
if number== number// 1 and number == number//number:
    print(number, "is a prime number.")
else:
    print(number, "is not a prime number.")


#challenge to find the max number out of all 
input1 = float(input("Enter first number: "))
input2 = float(input("Enter second number: "))
input3 = float(input("Enter third number: "))
if input1 >= input2 and input1 >= input3:
    print(input1, "is the maximum number.")
elif input2 >= input1 and input2 >= input3:
    print(input2, "is the maximum number.")
else:
    print(input3, "is the maximum number.")
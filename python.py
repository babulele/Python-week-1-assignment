num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))
operation = input("Enter the operation (+, -, *, /): ")
if operation == "+":
    num1 += num2
elif operation == "-":
    num1 -= num2
elif operation == "*":
    num1 *= num2
elif operation == "/":
    num1 /= num2
else:
    print('invalid operation')
print(num1)




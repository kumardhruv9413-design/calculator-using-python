num1 = int(input("Enter your first number:"))
num2 = int(input("Enter your second number:"))

op = input(). strip()    

if op == '+':
    print (num1 + num2)
elif op == '-':
    print (num1 - num2)
elif op == '*':
    print (num1 * num2)
elif op == '/':
    print (num1 / num2)
elif op == '//':
    print (num1 // num2)
elif op == '%':
    print (num1 % num2)
elif op == '**':
    print (num1 ** num2)
else:
    print("Invalid ")
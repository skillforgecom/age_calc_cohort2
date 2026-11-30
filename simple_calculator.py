def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

number_1 = float(input("Enter 1st number: "))
operation = input("Enter operation (+ , - , *): ")
number_2 = float(input("Enter 2nd number: "))

if operation == '+':
    result = add(number_1,number_2)
    print(result)

elif operation == '-':
    result = subtract(number_1,number_2)
    print(result)

elif operation == '*':
    result = multiply(number_1,number_2)
    print(result)

else:
    print("invalid opertor")
 
operator = input("Enter an operator (+ - * /): ").strip()# la methode strip permet d eliminer les espaces 

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num2 == 0:
        print("Impossible to divide by zero.")
        result = None
    else:
        result = num1 / num2
else:
    print(f"{operator} is not a valid operator.")
    result = None

if result is not None:
    print(f"Result: {result:.2f}") #2 chiffres apres la virgule si possible
    
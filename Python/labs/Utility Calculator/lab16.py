print("================================================")
print("   ENTERPRISE MODULAR UTILITY CALCULATOR      ")
print("================================================")
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide (a,b):
    if b== 0 :
        return None
    return a/b
def modulus(a,b):
    if b == 0:
        return None
    return a % b
def power(base,exp=2):
    return base**exp
def format_number(n):
    if n == int(n):
        return int(n)
    return n


history = []
while True :
    
    print("\nSelect an operation:")
    print("1.Addition(+)")
    print("Subtraction(-)")
    print("3.Multiplication(*)")
    print("4.Division(/)")
    print("5.Modulus/Remainder(%)")
    print("6.Power /Exponentiation (Default :Square)")
    print("7.View Calculation History")
    print("8.Exit")

    choice= input("Enter your choice(1-8):")
    if choice == "8":
        print("Exiting calculator . Goodbye!")
        break

    elif choice == "7":
        print("Calculation History:")
        if len(history) == 0:
            print("No calculations performed yet.")
        else:
            for record in history:
                print(record)
    elif choice in ["1","2", "3","4","5", "6"]:
        a = float(input("Enter first number:"))
        if choice == "6":
            exponent= input("Enter exponent (press Enter for default):")

            if exponent == "":
                result = power(a)
                operation = f"{format_number(a)}**2"
            else:
                b = float(exponent)
                result = power(a,b)
                operation = f"{format_number(a)}**{format_number(b)}"
        else:
            b = float(input("Enter second number:"))
            if choice == "1":
                result = add(a,b)
                operation = f"{format_number(a)} + {format_number(b)}"
            elif choice == "2":
                result = subtract(a,b)
                operation = f"{format_number(a)} - {format_number(b)}"
            elif choice == "3":
                result = multiply(a,b)
                operation = f"{format_number(a)}*{format_number(b)}"
            elif choice == "4":
                result= multiply(a,b)
                operation = f"{format_number(a)}/ {format_number(b)}"
            elif choice == "5": 
                result = modulus(a,b)
                operation = f"{format_number(a)} % {format_number(b)}"
        if result is None:
                print("Error:Cannot divide or perform modulus by zero.")
        else:
                result = format_number(result)
                print(f"[RESULT] {operation} = {result}")
                record = f"{operation} = {result}"
                history.append(record)
    else:
        print("Invalid choice ! Please select between 1 and 8.")    
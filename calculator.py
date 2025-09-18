# 1. Get the first number from the user
# We use float() to allow for decimal numbers (e.g., 5.5, 10.0)
# int() could be used if you only want whole numbers.
try:
    num1_str = input("Enter the first number: ")
    num1 = float(num1_str)
except ValueError:
    print("Invalid input for the first number. Please enter a valid number.")
    exit() # Exit the program if the input is not a valid number

# 2. Get the operator from the user
operator = input("Enter the operator (+, -, *, %, /): ")

# 3. Get the second number from the user
try:
    num2_str = input("Enter the second number: ")
    num2 = float(num2_str)
except ValueError:
    print("Invalid input for the second number. Please enter a valid number.")
    exit() # Exit the program if the input is not a valid number

# 4. Perform the calculation based on the operator using conditional statements
result = None # Initialize result variable

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '%':
    result = num1 % num2    
elif operator == '/':
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        result = num1 / num2
else:
    print("Error: Invalid operator. Please use +, -, *, %, or /.")

# 5. Display the result, if a valid calculation was performed
if result is not None: # Check if result was actually calculated (not None)
    print(f"The result of {num1} {operator} {num2} is: {result}")

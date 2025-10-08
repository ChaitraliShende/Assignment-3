# Task 1: Calculate Factorial Using a Function

# Step 1: Define a function to calculate factorial
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i   # Multiply each number to get factorial
    return fact

# Step 2: Take input from the user
num = int(input("Enter a number: "))

# Step 3: Call the function and display the result
result = factorial(num)
print(f"Factorial of {num} is: {result}")

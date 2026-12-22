# Simple Calculator - Version 1.0

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b

# Display messages
print("Welcome to Simple Calculator")
print("1. Addition")
print("2. Subtraction")

choice = input("Enter your choice: ")
# for input numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == "1":
    print("Result:", add(num1, num2))

elif choice == "2":
    print("Result:", subtract(num1, num2))

else:
    print("Invalid choice")
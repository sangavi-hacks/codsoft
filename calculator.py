print("Simple Calculator")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition\n2.Subraction\n3.Multiplication\n4.Division")

choice = input("Choose an operation (1-4): ")

if choice == "1":
    result = num1 + num2
    print("Answer =", result)

elif choice == "2":
    result = num1 - num2
    print("Answer =", result)

elif choice == "3":
    result = num1 * num2
    print("Answer =", result)

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print("Answer =", result)
    else:
        print("Cannot divide by zero.")

else:
    print("Invalid choice.")
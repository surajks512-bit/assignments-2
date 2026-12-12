def calculator():
    print("Select an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Floor Division (//)")
    print("6. Modulo (%)")
    print("7. Exponentiation (**)")

    choice = input("\nEnter choice (1-7): ").strip()

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if choice == "1":
        result = num1 + num2
        print(f"Result: {num1} + {num2} = {result}")
    elif choice == "2":
        result = num1 - num2
        print(f"Result: {num1} - {num2} = {result}")
    elif choice == "3":
        result = num1 * num2
        print(f"Result: {num1} * {num2} = {result}")
    elif choice == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero.")
        else:
            result = num1 / num2
            print(f"Result: {num1} / {num2} = {result}")
    elif choice == "5":
        if num2 == 0:
            print("Error: Cannot perform floor division by zero.")
        else:
            result = num1 // num2
            print(f"Result: {num1} // {num2} = {result}")
    elif choice == "6":
        if num2 == 0:
            print("Error: Cannot perform modulo by zero.")
        else:
            result = num1 % num2
            print(f"Result: {num1} % {num2} = {result}")
    elif choice == "7":
        result = num1 ** num2
        print(f"Result: {num1} ** {num2} = {result}")
    else:
        print("Invalid choice. Please select a number between 1 and 7.")


if __name__ == "__main__":
    calculator()
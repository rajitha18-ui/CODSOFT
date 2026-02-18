# SIMPLE CALCULATOR - Codsoft Task 
def calculator():
    print("===== SIMPLE CALCULATOR =====")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! Please enter numeric values.")
        return

    print("\nChoose operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("\nEnter your choice (1/2/3/4): ")
    
    if choice == '1':
        result = num1 + num2
        print(f"\nResult: {num1} + {num2} = {result}")

    elif choice == '2':
        result = num1 - num2
        print(f"\nResult: {num1} - {num2} = {result}")

    elif choice == '3':
        result = num1 * num2
        print(f"\nResult: {num1} * {num2} = {result}")
    
    elif choice == '4':
        if num2 == 0:
            print("\nError: Division by Zero is not allowed.")
        else:
            result = num1 / num2
            print(f"\nResult: {num1} / {num2} = {result}")

    else:
        print(f"\nInvalid choice! Please select 1-4.")


def run_again():
    while True:
        again = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if again in ['yes', 'y']:
            calculator()
        elif again in ['no', 'n']:
            print("\nThank you for using the calculator")
            break
        else:
            print("Please enter 'yes' or 'no'.")


# Run the calculator
if __name__ == "__main__":
    calculator()
    run_again()
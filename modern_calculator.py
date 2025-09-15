# List of calculator operations
choice_list = ["Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)", "Power (^)", "Modulus (%)", "Factorial (!)","Exit" ]

# Function to display menu
def show_menu():
    print(f"{'='*40}\n {" "*3}🖥️ Modern Python Calculator 🖥️{" "*3}\n{'='*40}")
    for number, each_choice in enumerate(choice_list, start=1):
        print(f"{' '*7}{number}. {each_choice}")  # Show each choice with number

# Operation functions with error handling and icons
def addition(num1, num2):
    try:
        return f"➕ Addition: {num1} + {num2} = {num1 + num2}"
    except Exception as e:
        return f"Error in addition: {e}"

def subtraction(num1, num2):
    try:
        return f"➖ Subtraction: {num1} - {num2} = {num1 - num2}"
    except Exception as e:
        return f"Error in subtraction: {e}"

def multiplication(num1, num2):
    try:
        return f"✖ Multiplication: {num1} × {num2} = {num1 * num2}"
    except Exception as e:
        return f"Error in multiplication: {e}"

def division(num1, num2):
    try:
        if num2 == 0:
            return "❌ Error: Division by zero is not allowed!"
        return f"➗ Division: {num1} ÷ {num2} = {num1 / num2}"
    except Exception as e:
        return f"Error in division: {e}"

def power(num1, num2):
    try:
        return f"⚡ Power: {num1} ^ {num2} = {num1 ** num2}"
    except Exception as e:
        return f"Error in power calculation: {e}"

def modulus(num1, num2):
    try:
        if num2 == 0:
            return "❌ Error: Modulus by zero is not allowed!"
        return f"% Modulus: {num1} % {num2} = {num1 % num2}"
    except Exception as e:
        return f"Error in modulus: {e}"

def factorial(fact_number):

    # factorial calculation
    fact = 1
    for i in range(fact_number, 1, -1):
        fact *= i
    return f"\n💡 Output: Factorial of {fact_number} = {fact}"



# Function to close calculator
def close():
    print("\n👋 Exiting calculator. Goodbye!")

# Function to ask user whether to continue or exit
def ask_continue():
    again = input("\n🔄 Do you want to perform another operation? (yes/no): ").strip().lower()
    if again not in ["yes", "y"]:
        print("\n👋 Thanks for using Smart Calculator. Goodbye!")
        return False  # Stop calculator
    return True  # Continue calculator

# Main calculator loop
def calculator():
    while True:
        show_menu()  # Display menu

        # Input choice with error handling
        try:
            choice = int(input("\n🔹 Enter your choice (1-8) and press Enter: "))
        except ValueError:
            print("❌ Invalid input! Please enter a number between 1 and 7.")
            continue
        #check for factorial
        if choice == 7:  # Factorial option
            try:
                fact_num = int(input(f"\n{' '*5}>>Enter a non-negative integer: "))
            except ValueError:
                print("\n❌ Invalid input! Please enter an integer.")
                continue
            print(factorial(fact_num))
            if not ask_continue():  # Ask to continue
                break
            else:
                continue

            
        if choice == 8:  # Exit option
            close()
            break

        if 1 <= choice <= 6:
            # Input numbers with error handling
            try:
                num1 = float(input(f"\n{' '*5}>>Enter first number: "))
                num2 = float(input(f"{' '*5}>>Enter second number: "))
            except ValueError:
                print("❌ Invalid number input! Please enter numeric values only.")
                continue

            # Execute operation using match-case
            match choice:
                case 1:
                    result = addition(num1, num2)
                case 2:
                    result = subtraction(num1, num2)
                case 3:
                    result = multiplication(num1, num2)
                case 4:
                    result = division(num1, num2)
                case 5:
                    result = power(num1, num2)
                case 6:
                    result = modulus(num1, num2)
                case _:
                    result = "\n❌ Invalid choice!"
            
            # Show output with standard icon
            print(f"\n💡 Output: {result}")

        else:
            print("\n❌ Invalid choice! Please select a number between 1 and 7.")

        # Ask if user wants to continue
        again = input("\n🔄 Do you want to perform another operation? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            print("\n👋 Thanks for using Smart Calculator. Goodbye!")
            break

# Start calculator
calculator()

"""
calculator.py
A simple calculator program using functions.
"""

def add(a=0, b=0):
    """
    Adds two numbers and returns the result.
    
    Parameters:
        a (float/int): First number (default 0)
        b (float/int): Second number (default 0)
    
    Returns:
        float/int: Sum of a and b
    """
    return a + b


def subtract(a=0, b=0):
    """
    Subtracts second number from first and returns the result.
    
    Parameters:
        a (float/int): First number (default 0)
        b (float/int): Second number (default 0)
    
    Returns:
        float/int: Difference of a and b
    """
    return a - b


def multiply(a=1, b=1):
    """
    Multiplies two numbers and returns the result.
    
    Parameters:
        a (float/int): First number (default 1)
        b (float/int): Second number (default 1)
    
    Returns:
        float/int: Product of a and b
    """
    return a * b


def divide(a=1, b=1):
    """
    Divides first number by second number and returns the result.
    Handles division by zero.
    
    Parameters:
        a (float/int): Numerator (default 1)
        b (float/int): Denominator (default 1)
    
    Returns:
        float: Division result
    
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def get_numbers():
    """
    Takes two numbers from the user and returns them.
    
    Returns:
        tuple: (a, b)
    """
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a, b


def show_menu():
    """
    Displays the calculator menu.
    """
    print("\n--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")


def perform_calculation(choice):
    """
    Performs calculation based on user's choice.
    
    Parameters:
        choice (str): User menu choice
    """
    if choice in ["1", "2", "3", "4"]:
        a, b = get_numbers()

        if choice == "1":
            print("Result:", add(a, b))

        elif choice == "2":
            print("Result:", subtract(a, b))

        elif choice == "3":
            print("Result:", multiply(a, b))

        elif choice == "4":
            try:
                print("Result:", divide(a, b))
            except ValueError as e:
                print("Error:", e)

    elif choice == "5":
        print("Exiting calculator... Bye!")
    else:
        print("Invalid choice! Please try again.")


def test_functions():
    """
    Tests each function independently.
    """
    print("\n--- Testing Functions ---")
    print("Add(10, 5) =", add(10, 5))
    print("Subtract(10, 5) =", subtract(10, 5))
    print("Multiply(10, 5) =", multiply(10, 5))
    
    try:
        print("Divide(10, 5) =", divide(10, 5))
        print("Divide(10, 0) =", divide(10, 0))
    except ValueError as e:
        print("Division Test Error:", e)


def main():
    """
    Main function to run the calculator program.
    """
    test_functions()  # test each function independently first

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            perform_calculation(choice)
            break
        else:
            perform_calculation(choice)


# Run the program
if __name__ == "__main__":
    main()

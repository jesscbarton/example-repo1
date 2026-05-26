
# create function for user to create calculations
def perform_calculations():
    # ask user to numbers in calculation
    while True:
        try:
            num1 = float(input("Enter the first number in your calculation: "))
            num2 = float(input("Enter the second number in your calculation: "))
            operation = input("Enter the operator (+, -, *, /): ")
    
            if operation not in ["+", "-", "*", "/"]: # not in is better than saying != "+", "-", etc
                raise ValueError("Invalid operation!")
            
    # calculations
            if operation == "+":
                 calc = num1 + num2
            elif operation == "-":
               calc = num1 - num2
            elif operation == "*":
                calc = num1 * num2
            elif operation == "/":
                if num2 == 0:
                    raise ZeroDivisionError("Cannot divide by 0")
                calc = num1 / num2

            # Record calculations into file
            with open("equation.txt", "a+", encoding="utf-8") as file: # with open means file opens and closes by itself
                file.write(f"{num1} {operation} {num2} = {round(calc, 2)}\n")
                print("\n You have successfully stored your calculation into equations.txt")
            break
        
        # Handle excpetion
        except (ValueError, ZeroDivisionError) as error:
            print(f"Error: {error}")

# Function that reads and displays previous equations
def print_previous_equations():
    try:
        with open("equations.txt", "r", encoding="utf-8") as file:
            equations = file.readlines()
        if equations:
            print("\nPrevious equations:")
            for equation in equations:
                print(equation.strip())
        else:
            print("\nNo previous equations found")
    except FileNotFoundError:
        print("No previous equations found") 

# Present calculator app
def calc_app():
    while True: 
        print("\nWelcome to the Calculator App!")
        print("1. Perform a calculation")
        print("2. Print previous calculations")
        print("3. Exit")
        choice = input("Enter your choice (1, 2 or 3): ")

        # Call function based on user choice
        if choice == "1":
            perform_calculations
        elif choice == "2":
            print_previous_equations
        elif choice == "3":
            break
    else:
        print("Invalid choice! Enter 1, 2 or 3)")

# start app
calc_app
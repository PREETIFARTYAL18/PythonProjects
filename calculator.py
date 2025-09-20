import math

def calculator():
    print("Welcome to the Python Calculator!")
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Square Root (√)")
    print("6. Power (^)")
    print("7. Factorial (!)")
    print("8. Trigonometric Functions (sin, cos, tan)")
    print("9. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-9): ")
        
        if choice == '9':
            print("Exiting Calculator. Goodbye!")
            break
        
        if choice in ['1', '2', '3', '4']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            if choice == '1':
                print(f"Result: {num1 + num2}")
            elif choice == '2':
                print(f"Result: {num1 - num2}")
            elif choice == '3':
                print(f"Result: {num1 * num2}")
            elif choice == '4':
                if num2 != 0:
                    print(f"Result: {num1 / num2}")
                else:
                    print("Error: Division by zero is not allowed.")
        
        elif choice == '5':
            num = float(input("Enter a number: "))
            if num >= 0:
                print(f"Square Root of {num}: {math.sqrt(num)}")
            else:
                print("Error: Square root of a negative number is not real.")
        
        elif choice == '6':
            base = float(input("Enter the base: "))
            exponent = float(input("Enter the exponent: "))
            print(f"Result: {math.pow(base, exponent)}")
        
        elif choice == '7':
            num = int(input("Enter a number: "))
            if num >= 0:
                print(f"Factorial of {num}: {math.factorial(num)}")
            else:
                print("Error: Factorial of a negative number is not defined.")
        
        elif choice == '8':
            print("\nChoose a function:")
            print("a. Sine (sin)")
            print("b. Cosine (cos)")
            print("c. Tangent (tan)")
            
            trig_choice = input("Enter your choice (a/b/c): ")
            angle = float(input("Enter the angle in degrees: "))
            radians = math.radians(angle)  # Convert degrees to radians
            
            if trig_choice == 'a':
                print(f"sin({angle}°): {math.sin(radians)}")
            elif trig_choice == 'b':
                print(f"cos({angle}°): {math.cos(radians)}")
            elif trig_choice == 'c':
                print(f"tan({angle}°): {math.tan(radians)}")
            else:
                print("Invalid choice.")
        
        else:
            print("Invalid choice. Please try again.")

calculator()

while True:
    print("\nMenu")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Thank You!")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == 1:
        print("Result =", num1 + num2)

    elif choice == 2:
        print("Result =", num1 - num2)

    elif choice == 3:
        print("Result =", num1 * num2)


    elif choice == 4:

        try:

            quotient = num1 / num2

            print('Result = ', quotient)

        except ZeroDivisionError:

            print("ERROR !! - Division by Zero Not Possible")

    else:
        print("Invalid Choice")
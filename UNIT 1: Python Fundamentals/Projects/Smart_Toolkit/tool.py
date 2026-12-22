
# Smart Toolkit - Python Unit 1 Mini Project

while True:
    print("\n===== SMART TOOLKIT =====")
    print("1. Calculator")
    print("2. BMI Calculator")
    print("3. Number Analyzer")
    print("4. Multiplication Table")
    print("5. Star Pyramid")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        a = float(input("First number: "))
        op = input("Operator (+, -, *, /): ")
        b = float(input("Second number: "))

        if op == "+":
            print("Result =", a + b)
        elif op == "-":
            print("Result =", a - b)
        elif op == "*":
            print("Result =", a * b)
        elif op == "/" and b != 0:
            print("Result =", a / b)
        else:
            print("Invalid operator or division by zero")

    elif choice == "2":
        weight = float(input("Weight (kg): "))
        height = float(input("Height (metres, e.g. 1.65): "))

        if weight <= 0 or height <= 0:
            print("Weight and height must be positive")
            continue

        bmi = weight / height ** 2
        print(f"Your BMI = {bmi:.1f}")

        # WHO adult categories
        if bmi < 18.5:
            print("Category: Underweight")
        elif bmi < 25:
            print("Category: Normal")
        elif bmi < 30:
            print("Category: Overweight")
        else:
            print("Category: Obese")

    elif choice == "3":
        num = int(input("Enter a positive number: "))

        if num <= 0:
            print("Please enter a positive number")
            continue

        temp = num
        total = 0
        rev = 0
        while temp > 0:
            digit = temp % 10
            total += digit
            rev = rev * 10 + digit
            temp //= 10

        print("Sum of digits =", total)
        print("Reverse =", rev)
        print("Palindrome:", num == rev)
        print("Even number:", num % 2 == 0)

        for i in range(2, num):
            if num % i == 0:
                print("Prime: False")
                break
        else:
            print("Prime:", num > 1)

    elif choice == "4":
        num = int(input("Enter a number: "))
        for i in range(1, 11):
            print(f"{num} x {i} = {num * i}")

    elif choice == "5":
        rows = int(input("Number of rows: "))
        for i in range(1, rows + 1):
            for s in range(rows - i):
                print(" ", end="")
            for j in range(2 * i - 1):
                print("*", end="")
            print()

    elif choice == "6":
        print("Thank you! Bye.")
        break

    else:
        print("Invalid choice, try again")

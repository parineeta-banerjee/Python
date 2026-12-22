
print("===================================")
print("       NUMBER DETECTIVE")
print("===================================")

while True:
    print("\nChoose an option:")
    print("1. Check Prime Number")
    print("2. Check Palindrome Number")
    print("3. Check Armstrong Number")
    print("4. Reverse a Number")
    print("5. Sum of Digits")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 6:
        print("Thank you for playing Number Detective!")
        break

    elif choice >= 1 and choice <= 5:

        num = int(input("Enter a positive number: "))

        if num < 0:
            print("Please enter a positive number.")

        else:

            if choice == 1:
                # Prime Number Check

                if num <= 1:
                    print(num, "is not a Prime Number.")
                else:
                    count = 0

                    for i in range(1, num + 1):
                        if num % i == 0:
                            count += 1

                    if count == 2:
                        print(num, "is a Prime Number.")
                    else:
                        print(num, "is not a Prime Number.")

            elif choice == 2:
                # Palindrome Number Check

                original = num
                reverse = 0

                while num > 0:
                    digit = num % 10
                    reverse = reverse * 10 + digit
                    num = num // 10

                if original == reverse:
                    print(original, "is a Palindrome Number.")
                else:
                    print(original, "is not a Palindrome Number.")

            elif choice == 3:
                # Armstrong Number Check

                original = num
                temp = num
                digits = 0

                if num == 0:
                    digits = 1
                else:
                    while temp > 0:
                        digits += 1
                        temp = temp // 10

                temp = num
                total = 0

                while temp > 0:
                    digit = temp % 10
                    total += digit ** digits
                    temp = temp // 10

                if original == total:
                    print(original, "is an Armstrong Number.")
                else:
                    print(original, "is not an Armstrong Number.")

            elif choice == 4:
                # Reverse a Number

                original = num
                reverse = 0

                while num > 0:
                    digit = num % 10
                    reverse = reverse * 10 + digit
                    num = num // 10

                print("Reverse of", original, "is", reverse)

            elif choice == 5:
                # Sum of Digits

                total = 0

                while num > 0:
                    digit = num % 10
                    total += digit
                    num = num // 10

                print("Sum of digits =", total)

    else:
        print("Invalid choice! Please select between 1 and 6.")

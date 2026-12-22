
print("================================")
print("       ATM BANKING SYSTEM")
print("================================")

correct_pin = 1234
balance = 10000
attempts = 0
daily_limit = 5000
daily_withdrawn = 0
logged_in = False

# PIN Verification
while attempts < 3:
    pin = int(input("\nEnter your 4-digit PIN: "))

    if pin == correct_pin:
        print("\nLogin Successful!")
        logged_in = True
        break
    else:
        attempts = attempts + 1
        print("Incorrect PIN!")
        print("Attempts remaining:", 3 - attempts)

if logged_in == False:
    print("\nYour account has been temporarily locked.")

else:
    print("\nWelcome to Your ATM!")

    # ATM Menu
    while True:
        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Daily Withdrawal Limit")
        print("5. Change PIN")
        print("6. Exit")
        print("==============================")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("\nAvailable Balance: Rs.", balance)

        elif choice == 2:
            amount = float(input("Enter deposit amount: Rs. "))

            if amount > 0:
                balance = balance + amount
                print("Amount deposited successfully!")
                print("Updated Balance: Rs.", balance)
            else:
                print("Please enter a valid amount.")

        elif choice == 3:
            amount = float(input("Enter withdrawal amount: Rs. "))

            if amount <= 0:
                print("Please enter a valid amount.")

            elif amount > balance:
                print("Insufficient Balance!")

            elif daily_withdrawn + amount > daily_limit:
                print("Daily withdrawal limit exceeded!")
                print("Remaining Limit: Rs.",
                      daily_limit - daily_withdrawn)

            else:
                balance = balance - amount
                daily_withdrawn = daily_withdrawn + amount

                print("Please collect your cash.")
                print("Remaining Balance: Rs.", balance)

        elif choice == 4:
            print("\nDaily Withdrawal Limit: Rs.", daily_limit)
            print("Already Withdrawn: Rs.", daily_withdrawn)
            print("Remaining Limit: Rs.",
                  daily_limit - daily_withdrawn)

        elif choice == 5:
            old_pin = int(input("Enter your current PIN: "))

            if old_pin == correct_pin:
                new_pin = int(input("Enter your new 4-digit PIN: "))

                if new_pin >= 1000 and new_pin <= 9999:
                    correct_pin = new_pin
                    print("PIN changed successfully!")
                else:
                    print("PIN must contain exactly 4 digits.")
            else:
                print("Incorrect current PIN!")

        elif choice == 6:
            print("\nThank you for using our ATM!")
            print("Have a nice day!")
            break

        else:
            print("Invalid choice! Please try again.")

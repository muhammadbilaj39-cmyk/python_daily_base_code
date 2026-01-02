correct_pin = "1234"
balance = 1000

# PIN check
pin = input("Enter PIN: ")

if pin != correct_pin:
    print("Wrong PIN. Card blocked.")
else:
    print("PIN accepted!")

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose (1-4): ")

        if choice == "1":
            print("Balance:", balance)

        elif choice == "2":
            deposit = float(input("Deposit amount: "))
            balance += deposit
            print("New balance:", balance)

        elif choice == "3":
            withdraw = float(input("Withdraw amount: "))
            if withdraw <= balance:
                balance -= withdraw
                print("New balance:", balance)
            else:
                print("Not enough balance")

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice")

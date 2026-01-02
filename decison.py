balance = 5000

print("\nWelcome to the ATM")
print("1. Check Balance")
print("2. Withdraw Money")
print("3. Deposit Money")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    print("Your balance is:", balance)

elif choice == 2:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance -= amount
        print("Withdrawal successful!")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance!")

elif choice == 3:
    amount = int(input("Enter deposit amount: "))
    balance += amount
    print("Deposit successful!")
    print("Updated balance:", balance)

else:
    print("Invalid choice! Please select 1, 2, or 3.")
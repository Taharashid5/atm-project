from atm import ATM

atm = ATM()

while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        print("Balance:", atm.check_balance())

    elif choice == "2":
        amount = int(input("Enter amount: "))
        print(atm.deposit(amount))

    elif choice == "3":
        amount = int(input("Enter amount": "))
        print(atm.withdraw(amount))

    elif choice == "4":
        print("Thank you. Goodbye!")
        break

    else:
        print("Invalid option")
      

def atm_simulation():
    balance = 10000
    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print(f"Your balance is: {balance}")
        elif choice == "2":
            try:
                deposit = float(input("Enter the amount to deposit: "))
                balance += deposit
                print(f"{deposit} has been added to your balance.")
            except ValueError:
                print("Invalid amount.")
        elif choice == "3":
            try:
                withdraw = float(input("Enter the amount to withdraw: "))
                if withdraw <= balance:
                    balance -= withdraw
                    print(f"{withdraw} has been withdrawn from your account.")
                else:
                    print("Insufficient balance.")
            except ValueError:
                print("Invalid amount.")
        elif choice == "4":
            print("Exiting. Thank you for using our ATM!")
            break
        else:
            print("Invalid choice.")

atm_simulation()
balance=0
while True:
    print("\n----Bank Account System----")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        print("Current balance: ",balance)

    elif choice=="2":
        amount=float(input("Enter deposit amount: "))

        if amount>0:
            balance += amount
            print("Deposit Successful!")
            print("Current balance: ",balance)
        else:
            print("Invalid amount!")

    elif choice=="3":
        amount=float(input("Enter withdrawal amount: "))

        if amount<=balance:
            balance-=amount
            print("Withdrawal Successful.")
            print("Current balance: ",balance)
        else:
            print("Insufficient balance.")

    elif choice=="4":
        print("Thank you.")
        break

    else:
        print("Invalid choice!")



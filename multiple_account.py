accounts=[]
while True:
    print("\n----Multiple Bank Account System----")
    print("1.Create Account")
    print("2.View Account")
    print("3.Deposit Money")
    print("4.Withdrawal Money")
    print("5.Search Account")
    print("6.Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        name=input("Enter account holder name: ")

        account={
            "name":name,
            "balance":0
        }
        accounts.append(account)
        print("Account created successfully.")

    elif choice=="2":
        if len(accounts)==0:
            print("No account found.")

        else:
            for account in accounts:
                print("Name: ",account["name"])
                print("Balance: ",account["balance"])

    elif choice=="3":
        name=input("Enter account holder name: ")

        found=False
        for account in accounts:
            if account["name"].lower()==name.lower():
                found=True

                amount=float(input("Enter deposit amount: "))
                if amount>0:
                    account["balance"]+=amount
                    print("Deposit successful!")
                    print("New Balance: ",account["balance"])
                else:
                    print("Invalid amount.")

                break
        if not found:
            print("No account found.")

    elif choice=="4":
        name=input("Enter account holder name: ")

        found=False
        for account in accounts:
            if account["name"].lower()==name.lower():
                found=True
                amount=float(input("Enter withdrawal amount: "))

                if amount<=account["balance"]:
                    account["balance"]-=amount
                    print("Withdrawal Successful.")
                    print("Remaining balance: ",account["balance"])

                else:
                    print("Insufficient balance.")
                break
        if not found:
            print("No account found.")

    elif choice=="5":
        name=input("Enter account holder name: ")
        found=False

        for account in accounts:
            if account["name"].lower()==name.lower():
                found=True
                print("\nAccount found")
                print("Name: ",account["name"])
                print("Balance: ",account["balance"])

                break

        if not found:
            print("Account is not found.")

    elif choice=="6":
        print("Thank you.")
        break

    else:
        print("Invalid choice!")







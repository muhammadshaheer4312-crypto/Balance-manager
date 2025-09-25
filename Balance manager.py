def deposit ():
    deposit = int(input("Deposit Amount: "))
    balance = int(input("Curent Balance: "))
    curentbal = deposit + balance
    print("Thank You for Chosing Mezan Bank")
    print(f"Your amount {deposit} Pkr")
    print(f"Your Curent Balance is{curentbal}")
    
deposit()    
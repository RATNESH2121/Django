Balance=25000
password="1234"
while True:
    print("\n ------ ATM-----")
    print("1.Deposit Money")
    print("2.Withdraw Money")
    print("3.Check Balance")
    print("4.Reset Password")
    print("5.Exit")
    
    choice=input("Enter your choice from(1-4):")
    if  choice=="1":
        b=input("Enter the Pin Code:")
        if password==b:
            print ("")
            Amount=float(input("Enter the amount of deposit:"))
            Balance=Balance+Amount 
            print (f"Amount is deposited successfully")
        else:
            print ("Invalid Pin Code")
        a=input("do you want to check balance: ")
        a=a.strip().lower()
        if a=="yes":
                print(f"Checking the balance...{Balance}")
        elif a=="no":
            print("okay \n Thank you.")
        else:
            print("Error. Please type 'yes' or 'no' ")
    elif choice=="2":
                Amount=float(input(f"Enter the amount of withdraw:"))
                b=input("Enter the Pin Code:")
                if Balance>=Amount:
                    if password==b:
                        Balance=Balance-Amount
                        print(f"{Amount}is withdrawn")
                    else:
                        print("Invalid Pin Code")
                else:
                    print("Insufficient Balance")
                a=input("do you want to check balance: ")
                a=a.strip().lower()
                if a=="yes":
                    print(f"Checking the balance...{Balance}")
                elif a=="no":
                    print("okay \n Thank you.")
                else:
                    print("Error. Please type 'yes' or 'no' ")
    elif choice=="3":
        b=input("Enter the Pin Code:")
        if password==b:
            #  print(f"{Amount} is withdrawn")
            #  if password==b:
            print(f"{Balance}")
        else:
            print ("Invalid Pin Code")
    elif choice=="4": 
        password = input("Enter new password: ")
        print("Password reset successfully")
    elif choice=="5":
        print("Thank You for using ATM.")
        break
        
    else:
        print("Invalid choice. please try again ") 
#account variable setup:
account_holder = "Rizwan Haider"
account_number = 1123443
balance = 15000.0
account_pin = 4321
print(f"Welcome, {account_holder} \nA/C :{account_number}")
    
attempt = 4
user_want = 1
while attempt>0 and user_want == 1:
    print(attempt)
    user_in_pin = int(input("Enter Your PIN :"))
    # if user_want == 0:
    #     break

    if user_in_pin == account_pin and attempt >0 and user_want ==1:
      print("Access Granted.")
      while True:
        option = int(input("1.Check Balance, 2.Deposit , 3.Withdraw, 4.Exit :"))

        #Balance_Check
        if option == 1:
            print(f"{balance}")

        #Deposite
        elif option == 2:
            deposite_amount = int(input("Enter Deposit Amount :"))
            balance+=deposite_amount
            print(f"{balance}") 

        
        # WIthdraw 
        elif option==3 and limit ==1:
            withdraw_amount = int(input("Enter Withdraw Amount :"))
            if option ==3 and withdraw_amount < balance :
               balance-= (balance * 0.015)
               balance-=withdraw_amount
               print(f"{balance}")
            elif option ==3 and withdraw_amount > balance :
               print("Sorry,Sufficient Balance.")
        # Exit
        elif option == 4:   
            user_want -= 1     
            break       

        else:
            print("Please,Enter Given Option i.e,(1,2,3,4)") 
                     

    elif user_in_pin != account_pin and attempt >0 and user_want == 1:
      print("Incorrect,PIN! Access Denied.")
      attempt -=1  
    



from bank_data import customers, save_data

def customer_works(card_num):
    while True:
        print("----costomers work----")
        print("1. deposit")
        print("2. transfer")
        print("3. change password")
        print("4. check balance")
        print("5. Exit")
        choice = input("select your order : (1--->5)")
        if choice == "1":
            cash = int(input("enter your cash : "))
            if cash > 0 :
                customers[card_num]["balance"] += cash
                save_data()
                print("deposit successfully!")
            else:
                print("invalid deposit")
        elif choice == "2":
            receiver = input("add receiver card number : ")
            cash = int(input("enter your cash : "))
            if receiver not in customers:
                print("receiver not found!")
            elif receiver == card_num :
                print("can not transfer to your own card!")
            elif cash <= 0:
                print("invalid cash")
            elif customers[card_num]["balance"] >= cash:
                customers[card_num]["balance"] -= cash
                customers[receiver]["balance"] += cash
                save_data()
                print("transfer successfully!")
            else:
                print("not valid balance!")
        elif choice == "3":
            old_pass = input("enter your old password : ")
            if customers[card_num]["password"] == old_pass:
                new_pass = input("enter new password : ")
                customers[card_num]["password"] = new_pass
                save_data()
                print("password changed!")
            else:
                print("incorrect password!")
        elif choice == "4":
            print(f"balance : {customers[card_num]["balance"]}")
        elif choice == "5":
            break
        else :
            print("invalide choice!!")
card_num = input("enter your card number : ")
password = input("enter your password : ")
if card_num in customers and customers[card_num]["password"] == password:
    print("login succssfull")
    customer_works(card_num)
else:
    print("login faild!")
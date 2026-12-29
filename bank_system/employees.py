import random
from bank_data import employees, customers, save_data

def employees_works():
    while True:
        print("----employees works----")
        print("1. add member ")
        print("2. remove member ")
        print("3. Exit")
        choice = input("enter your work : (1-->3) ")
        if choice == "1":
            member_name = input("member name : ")
            password = input("member new password : ")
            while True:
                card_num = str(random.randint(1000000000000000,9999999999999999))
                if card_num not in customers:
                    break
            customers[card_num] = {
                "name": member_name,
                "password": password,
                "balance": 0
            }
            save_data()
            print(f"customer created succesfully")
            print(f"card number : {card_num}")
        elif choice == "2":
            card_num = input("enter card number : ")
            if card_num in customers:
                if customers[card_num]["balancs"] == 0 :
                    del customers[card_num]
                    save_data()
                    print("customer removed succesfully!")
                else:
                    print("customer cannot removed because have balance in this account")
            else:
                print("customer not found!")
        elif choice == "3":
            break
        else:
            print("invalid choice please try again! ")

username = input("employee username : ")   
password = input("employee password : ") 
if username in employees and employees[username] == password :
    employees_works()
else:
    print("login faild!")
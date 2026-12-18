# username is (admin) but change it as soon as possible.
# password is (1234) but change it as soon as possible.

from bank_data import employees, customers, save_data

def admin_works():
    while True:
        print(" ----admin jobs---- ")
        print("1. add employees")
        print("2. remove employees")
        print("3. total bamk balance")
        print("4. exit")
        choice = input("choose your work :(1-->4)")
        if choice == "1":
            username = input("user name : ")
            password = input("enter new password : ")
            if username not in employees :
                employees[username] = password
                save_data()
                print("new member add succesful !")
            else :
                print("member already add !")
        elif choice == "2":
            username = input("username : ")
            if username in employees :
                del employees[username]
                save_data()
                print("member removed !")
            else:
                print("member NOT found !")
        elif choice == "3":
            total_balance = 0
            for customer in customers.values():
                total_balance += customer["balance"]
            print(f"total balance :  {total_balance}")
        elif choice == "4":
            break
username = input("admin username : ")   # username is (admin) but change it as soon as possible.
password = input("admin password : ") # password is (1234) but change it as soon as possible.
if username == "admin" and password == "1234":
    admin_works()
else:
    print("login fail")
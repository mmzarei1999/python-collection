# username is (admin) but change it as soon as possible.
# password is (1234) but change it as soon as possible.

from bank_data import employees, customers, admin, save_data

def add_employee():
    username = input("user name : ")
    password = input("enter new password : ")
    if username not in employees:
        employees[username] = password
        save_data()
        print("new member add succesful !")
    else:
        print("member already add !")
def remove_employee():
    username = input("username : ")
    if username in employees:
        del employees[username]
        save_data()
        print("member removed !!")
    else:
        print("member not found!!! ")
def total_bank_balance():
    total_balance = 0
    for customer in customers.values():
        total_balance += customer["balance"]
    print(f"total balance : {total_balance}")
def admin_change_userpass():
    current_pass = input("enter current password : ")
    if current_pass == admin["password"]:
        new_username = input("enter new username : ")
        new_password = input("enter new password : ")
        if new_username and new_password:
            admin["username"] = new_username
            admin["password"] = new_password
            save_data()
            print("admin changed info successfully!!")
        else:
            print("user and pass not changed!!!")
    else:
        print("incorrect password!!")
def admin_works():

    while True:
        print(" ----admin jobs---- ")
        print("1. add employees")
        print("2. remove employees")
        print("3. total bamk balance")
        print("4.change admin user and pass")
        print("5. exit")
        choice = input("choose your work :(1-->5)")
        if choice == "1":
            add_employee()
        elif choice == "2":
            remove_employee()
        elif choice == "3":
            total_bank_balance()
        elif choice == "4":
            admin_change_userpass()
        elif choice == "5":
            break
        else:
            print("invalid choice!!!")
def admin_login():
    username = input("admin username : ")   # username is (admin) but change it as soon as possible.
    password = input("admin password : ") # password is (1234) but change it as soon as possible.
    if username == admin["username"] and password == admin["password"]:
        admin_works()
    else:
        print("login fail")
if __name__ == "__main__":
    admin_login()
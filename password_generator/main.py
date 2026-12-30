from pass_gen import generate_password
from check_pass import check_password
def main():
    print("1.if you want your own pass press 1 ")
    print("2.if you want random pass press 2 ")
    choice = input("choose an option (1 or 2): ")
    if choice == "1":
        password = input("enter your own pass : ")
        score = check_password(password)

    elif choice == "2":
        length = int(input("enter number of charecter : "))
        result = generate_password(length)
        if result:
            print("final password is : ", result)
            check_password(result)
        else:
            print("invalid choice!")
if __name__ == "__main__":
    main()

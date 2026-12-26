def check_password(password):
    lower = False
    upper = False
    number = False
    symbol = False
    for charecter in password:
        if charecter.islower():
            lower = True
        elif charecter.isupper():
            upper = True
        elif charecter.isdigit():
            number = True
        if charecter in "!@#$^&":
            symbol = True

    length = len(password) >= 10

    result = [lower and upper, number, symbol, length]
    score = result.count(True) * 25
    print("password strenght :", score)
    if score == 100:
        print("strong password!")
    elif score == 75:
        print("medium password!")
    elif score == 50:
        print("weak password!")
    else:
        print("very weak password try harder!")
# password = input("enter your password : ")
# check_password(password) 

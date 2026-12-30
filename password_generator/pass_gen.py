import random
lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$&^"
all_charecters = lower_alphabet + upper_alphabet + numbers + symbols
def generate_password(length):
    if length < 10:
        print("password must be at least 10 charecter!")
        return
    password = []
    password.append(random.choice(lower_alphabet))
    password.append(random.choice(upper_alphabet))
    password.append(random.choice(numbers))
    password.append(random.choice(symbols))
    for i in range(length - 4):
        password.append(random.choice(all_charecters))
    random.shuffle(password)
    result = "".join(password)
    return result
    for i in password:
        result += i
    return result

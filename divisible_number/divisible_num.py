count = 0
for number in range(600, 2001):
    if number % 3 == 0 and number % 7 != 0:
        print(number)
        count += 1
print("total number : ", count)
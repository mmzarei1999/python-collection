persian_day = (
    "یکم", "دوم", "سوم", "چهارم", "پنجم", "ششم",
    "هفتم", "هشتم", "نهم", "دهم", "یازدهم", "دوازدهم",
    "سیزدهم", "چهاردهم", "پانزدهم", "شانزدهم", "هفدهم",
    "هجدهم", "نوزدهم", "بیستم", "بیست و یکم", "بیست و دوم",
    "بیست و سوم", "بیست و چهارم", "بیست و پنجم", "بیست و ششم",
    "بیست و هفتم", "بیست و هشتم", "بیست و نهم", "سی ام", "سی و یکم"
)
persian_month = (
    "فروردین", "اردیبهشت", "خرداد",
    "تیر", "مرداد", "شهریور",
    "مهر", "آبان", "آذر",
    "دی", "بهمن", "اسفند"
)
persian_numbers = (
    "صفر", "یک", "دو", "سه", "چهار", "پنج",
    "شش", "هفت", "هشت", "نه", "ده", "یازده",
    "دوازده", "سیزده", "چهارده", "پانزده",
    "شانزده", "هیفده", "هیجده", "نوزده", "بیست",
    "سی", "چهل", "پنجاه", "شصت", "هفتاد", "هشتاد",
    "نود", "صد", "دویست", "سیصد", "چهارصد", "پانصد",
    "ششصد", "هفتصد", "هشتصد", "نهصد"
)
def date_to_text(number):
    if number < 20:
        return persian_numbers[number]
    elif number < 100:
        tens = number // 10
        ones = number % 10

        result = persian_numbers[tens + 18]
        
        if ones != 0 :
            result += "و" + persian_numbers[ones]
        return result
    elif number < 1000:
        hundreds = number // 100
        remain = number % 100
        result = persian_numbers[hundreds + 27]
        if remain != 0 :
            result += "و" + date_to_text(remain)
        return result
    else:
        thousands = number // 1000
        remain = number % 1000
        result = date_to_text(thousands) + "هزار"
        if remain != 0 :
            result += "و" + date_to_text(remain)
        return result
print("enter your birthday date part by part : 1.day 2.month 3.year ")
try:
    day = int(input("enter your birth day : "))
    month = int(input("enter your birth month : "))
    year = int(input("enter your birth year : "))
except ValueError:
    print("invalid input! please enter number only!!!")
    exit()
if 1 <= month <= 6:
    max_day_in_month = 31
elif 7 <= month <= 11:
    max_day_in_month = 30
elif month == 12: 
    max_day_in_month = 29
else:
    max_day_in_month = 0

if 1 <= month <= 12 and 1 <= day <= max_day_in_month and 0 <= year <= 9999:
    print("\n your birthday date is : ")
    print(
        persian_day[day - 1],
        persian_month[month - 1],
        date_to_text(year)
    )
else:
    print("invalid date !!!")
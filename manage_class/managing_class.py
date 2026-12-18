python_class = set()
cooking_class = set()
basketball_class = set()
while True:
    name = input("enter student name or press exit : ")
    if name.lower() == "exit":
        break
    class_number = input("enter class number : \n1.python, 2.cooking, 3.basketball ")
    if class_number == "1":
        python_class.add(name)
    elif class_number == "2":
        cooking_class.add(name)
    elif class_number == "3":
        basketball_class.add(name)
    else:
        print("invalid class number!")
all_student = python_class.union(cooking_class, basketball_class)
print("\n all student :", all_student)

student_2_3 = cooking_class.intersection(basketball_class)
print("\n student in classes 2 and 3 :", student_2_3)
student_1_2 = python_class.intersection(cooking_class)
result = student_1_2.difference(basketball_class)
print("\n students in class 1 and 2 but not in class 3:", result)
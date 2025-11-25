try:
    value = 10/0
    print(value)
except ZeroDivisionError:
    print("Division by zero error.")
try:
    age = int(input("Enter your age: "))  # If the user writes twenty, there will be error.
    print("Your age is" + age)
except ValueError:
    print("Invalid input!")

try:
    list1 = [1, 2, 3, 4]
    print(list1[6])
except IndexError:
    print("Index doesn't exist!")

try:
    num = int("Hello")
    print(num)
except ValueError as error:
    print(error)

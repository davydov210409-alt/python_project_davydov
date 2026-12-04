def AddRightDigit(D, K):
    return K * 10 + D


k = input("Введите целое положительное число K: ")
while type(k) != int or k <= 0:
    try:
        k = int(k)
        if k <= 0:
            print("Число K должно быть больше 0!")
            k = input("Введите целое положительное число K: ")
    except ValueError:
        print("Неправильно ввели!")
        k = input("Введите целое положительное число K: ")

d1 = input("Введите первую цифру D1 (0-9): ")
while type(d1) != int or not (0 <= d1 <= 9):
    try:
        d1 = int(d1)
        if not (0 <= d1 <= 9):
            print("Цифра должна быть от 0 до 9!")
            d1 = input("Введите первую цифру D1 (0-9): ")
    except ValueError:
        print("Неправильно ввели!")
        d1 = input("Введите первую цифру D1 (0-9): ")

d2 = input("Введите вторую цифру D2 (0-9): ")
while type(d2) != int or not (0 <= d2 <= 9):
    try:
        d2 = int(d2)
        if not (0 <= d2 <= 9):
            print("Цифра должна быть от 0 до 9!")
            d2 = input("Введите вторую цифру D2 (0-9): ")
    except ValueError:
        print("Неправильно ввели!")
        d2 = input("Введите вторую цифру D2 (0-9): ")

k = AddRightDigit(d1, k)
print("После добавления D1:", k)

k = AddRightDigit(d2, k)
print("После добавления D2:", k)

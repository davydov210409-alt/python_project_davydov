# Проверяем находится ли B строго между A и C
while True:
    try:
        a = int(input("Введите A: "))
        break
    except ValueError:
        print("Нужно ввести целое число.")

while True:
    try:
        b = int(input("Введите B: "))
        break
    except ValueError:
        print("Нужно ввести целое число.")

while True:
    try:
        c = int(input("Введите C: "))
        break
    except ValueError:
        print("Нужно ввести целое число.")

between = (a < b < c) or (c < b < a)
print(between)
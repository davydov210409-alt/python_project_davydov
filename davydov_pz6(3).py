import random

n = input("Введите размер списка N: ")
while type(n) != int or n <= 0:
    try:
        n = int(n)
        if n <= 0:
            print("Размер должен быть больше 0!")
            n = input("Введите размер списка N: ")
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите размер списка N: ")

a = []
i = 0
while i < n:
    a.append(random.randint(-20, 20))
    i += 1

print("Исходный список:", a)

res = a.copy()
i = 0
while i < n:
    if n == 1:
        res[i] = a[i] ** 2
    elif i == 0 and a[i] < a[i + 1]:
        res[i] = a[i] ** 2
    elif i == n - 1 and a[i] < a[i - 1]:
        res[i] = a[i] ** 2
    elif 0 < i < n - 1 and a[i] < a[i - 1] and a[i] < a[i + 1]:
        res[i] = a[i] ** 2
    i += 1

print("Результирующий список:", res)

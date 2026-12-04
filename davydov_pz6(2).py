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
    a.append(random.randint(-50, 50))
    i += 1

print("Исходный список:", a)

loc_max = []
i = 0
while i < n:
    if n == 1:
        loc_max.append(a[i])
    elif i == 0 and a[i] > a[i + 1]:
        loc_max.append(a[i])
    elif i == n - 1 and a[i] > a[i - 1]:
        loc_max.append(a[i])
    elif 0 < i < n - 1 and a[i] > a[i - 1] and a[i] > a[i + 1]:
        loc_max.append(a[i])
    i += 1

print("Локальные максимумы:", loc_max)
if len(loc_max) > 0:
    print("Минимальный из локальных максимумов:", min(loc_max))
else:
    print("Локальных максимумов нет")

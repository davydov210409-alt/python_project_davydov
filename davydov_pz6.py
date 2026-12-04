import random

a = []
i = 0
while i < 10:
    a.append(random.randint(0, 50))
    i += 1

print("Исходный список:", a)

res = []
k = 0
i = 0
while i < 10:
    if a[i] % 2 != 0:
        res.append(a[i])
        k += 1
    i += 1

print("Нечетные числа:", res)
print("Количество K:", k)

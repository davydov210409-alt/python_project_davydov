p = input("Введите процент P (0 < P < 50): ")
while type(p) != float or not (0 < p < 50):
    try:
        p = float(p)
        if not (0 < p < 50):
            print("Процент должен быть от 0 до 50!")
            p = input("Введите процент P (0 < P < 50): ")
    except ValueError:
        print("Неправильно ввели!")
        p = input("Введите процент P (0 < P < 50): ")

d = 10.0
s = 10.0
k = 1

while s <= 200:
    k += 1
    d += d * (p / 100)
    s += d

print("Количество дней K:", k)
print("Суммарный пробег S:", s)

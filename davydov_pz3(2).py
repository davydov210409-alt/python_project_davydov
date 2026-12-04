# Переводим массу в килограммы
while True:
    try:
        nomer = int(input("Введите номер единицы массы от 1 до 5: "))
        if 1 <= nomer <= 5:
            break
        print("Номер должен быть от 1 до 5.")
    except ValueError:
        print("Нужно ввести целое число.")

while True:
    try:
        massa = float(input("Введите массу тела: "))
        break
    except ValueError:
        print("Введите число, например 2.5.")

if nomer == 1:
    k = 1
elif nomer == 2:
    k = 0.000001
elif nomer == 3:
    k = 0.001
elif nomer == 4:
    k = 1000
else:
    k = 100

massa_kg = massa * k
print("Масса в килограммах:", massa_kg)

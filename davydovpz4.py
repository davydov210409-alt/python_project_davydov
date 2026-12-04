while True:
    try:
        a = int(input("Введите целое число A: "))
        break
    except ValueError:
        print("Ошибка! Нужно ввести целое число.")

while True:
    try:
        b = int(input("Введите целое число B (B > A): "))
        if b > a:
            break
        print("Ошибка! Число B должно быть больше A.")
    except ValueError:
        print("Ошибка! Нужно ввести целое число.")

product = 1
current = a
while current <= b:
    product *= current
    current += 1

print(f"Произведение целых чисел от {a} до {b}: {product}")

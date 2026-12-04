def sum_range(n, m):
    s = 0
    while n <= m:
        s += n
        n += 1
    return s


n = input("Введите целое число n: ")
while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите целое число n: ")

m = input("Введите целое число m (m >= n): ")
while type(m) != int or m < n:
    try:
        m = int(m)
        if m < n:
            print("Число m должно быть больше или равно n!")
            m = input("Введите целое число m (m >= n): ")
    except ValueError:
        print("Неправильно ввели!")
        m = input("Введите целое число m (m >= n): ")

print("Сумма чисел ряда:", sum_range(n, m))

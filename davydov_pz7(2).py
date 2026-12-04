path = input("Введите полное имя файла: ")
while "." not in path:
    print("В имени файла должно быть расширение (через точку)!")
    path = input("Введите полное имя файла: ")

print("Исходная строка:", path)

dot_index = path.rfind(".")
ext = path[dot_index + 1:]

print("Расширение файла:", ext)

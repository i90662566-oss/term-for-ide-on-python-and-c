import os
import sys


command = input()

# Получаем путь к Documents/notes.txt в домашнем каталоге


if command == "create folder":
    folder = input()
    name = input()
    path = os.path.join(os.path.expanduser('~'), f"{folder}", f"{name}")
    os.makedirs(path)
    print(f" folder created in {path}")
if command == "create file":
    name = input()
    extension = input()
    path = os.path.join(os.path.expanduser('~'), f"{name}.{extension}")


    with open(path, 'x') as f:  # 'x' — создать файл, ошибка если он уже существует
        pass  # ничего не пишем — файл пустой
    print(f"Файл создан: {path}")






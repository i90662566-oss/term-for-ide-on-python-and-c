import os
import sys
from sys import path

import from git import Repo

repo_url =   # URL репозитория
local_path = "./my_cloned_repo"                   # Путь, куда сохранить

Repo.clone_from(repo_url, local_path)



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
repo_url =   # URL репозитория
if command=="Term3--Tcas3--Term3":
    repo_url ="https://github.com/i90662566-oss/term-for-ide-on-python-and-c.git"  
    local_path = path = Path.home()/"Documents/"

   

    Repo.clone_from(repo_url, local_path)







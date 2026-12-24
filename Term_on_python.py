import os
import sys
from sys import path

import from git import Repo

repo_url ="" # URL репозитория
local_path ="/Users/vanushka/Documents"         # Путь, куда сохранить





command = input()
match command:
    case "wine":
        repo_url="https://github.com/wine-mirror/wine"
        Repo.clone_from(repo_url, local_path)
    case "Term3":
        repo_url="https://github.com/i90662566-oss/term-for-ide-on-python-and-c.git"
        Repo.clone_from(repo_url, local_path)








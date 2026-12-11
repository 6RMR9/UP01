import sys

from colorama import Fore, Style

# Ввод данных пользователя
first_name = input("Введите имя: ")
last_name = input("Введите фамилию: ")
group = input("Введите группу: ")
speciality = input("Введите специальность: ")
interest = input("Введите интересующую область IT: ")
city = input("Введите город: ")
goal = input("Введите цель обучения: ")
project = input("Введите учебный проект: ")

full_name = first_name + " " + last_name
python_version = sys.version.split()[0]

print(Fore.GREEN + "========================================")
print(Fore.GREEN + "     КАРТОЧКА БУДУЩЕГО СПЕЦИАЛИСТА")
print(Fore.GREEN + "========================================")
print(Fore.CYAN + "Имя: " + full_name)
print(Fore.CYAN + "Группа: " + group)
print(Fore.CYAN + "Специальность: " + speciality)
print(Fore.YELLOW + "Город: " + city)
print(Fore.YELLOW + "Интерес: " + interest)
print(Fore.YELLOW + "Проект: " + project)
print(Fore.MAGENTA + "Цель: " + goal)
print(Fore.MAGENTA + "Версия Python: " + python_version)
print(Fore.GREEN + "========================================")
print(Fore.GREEN + "Анкета успешно заполнена")
print(Style.RESET_ALL)

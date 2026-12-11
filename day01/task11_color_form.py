from colorama import Fore, Style

name = input("Введите имя: ")
surname = input("Введите фамилию: ")
group = input("Введите группу: ")
speciality = input("Введите специальность: ")

print(Fore.GREEN + "=== ЦВЕТНАЯ АНКЕТА ===")
print(Fore.CYAN + "Имя: " + name)
print(Fore.CYAN + "Фамилия: " + surname)
print(Fore.YELLOW + "Группа: " + group)
print(Fore.YELLOW + "Специальность: " + speciality)
print(Fore.GREEN + "Работа завершена")
print(Style.RESET_ALL)

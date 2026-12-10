from colorama import Fore, Style

name = input("Введите имя: ")
surname = input("Введите фамилию: ")
group = input("Введите группу: ")
speciality = input("Введите специальность: ")
interest = input("Введите интересующую область IT: ")

print(Fore.GREEN + "==============================")
print(Fore.GREEN + "       КАРТОЧКА СТУДЕНТА")
print(Fore.GREEN + "==============================")
print(Fore.CYAN + "Имя: " + name)
print(Fore.CYAN + "Фамилия: " + surname)
print(Fore.CYAN + "Группа: " + group)
print(Fore.CYAN + "Специальность: " + speciality)
print(Fore.CYAN + "Интерес: " + interest)
print(Fore.GREEN + "==============================")
print(Style.RESET_ALL + "Рабочее окружение подготовлено")

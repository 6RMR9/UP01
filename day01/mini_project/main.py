from colorama import Fore, Style

name = input("Введите имя: ")
group = input("Введите группу: ")

print(Fore.GREEN + "=== НОВЫЙ МИНИ-ПРОЕКТ ===")
print(Fore.CYAN + "Имя: " + name)
print(Fore.CYAN + "Группа: " + group)
print(Fore.GREEN + "Окружение мини-проекта работает")
print(Style.RESET_ALL)

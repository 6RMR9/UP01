from colorama import Fore, Style

first_name = input("Введите имя: ")
last_name = input("Введите фамилию: ")
group = input("Введите группу: ")
project = input("Название предполагаемого проекта: ")
role = input("Роль участника в проекте: ")
technology = input("Какую технологию хотите изучить: ")

print(Fore.GREEN + "=== КАРТОЧКА УЧАСТНИКА IT-ПРОЕКТА ===")
print(Fore.CYAN + "Участник: " + first_name + " " + last_name)
print(Fore.CYAN + "Группа: " + group)
print(Fore.YELLOW + "Проект: " + project)
print(Fore.YELLOW + "Роль: " + role)
print(Fore.MAGENTA + "Технология: " + technology)
print(Fore.GREEN + "Регистрация участника завершена")
print(Style.RESET_ALL)

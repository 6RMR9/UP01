name = input("Введите имя: ")
surname = input("Введите фамилию: ")
age = int(input("Введите возраст: "))
height = float(input("Введите рост в метрах: "))
technology = input("Введите любимую IT-технологию: ")

full_name = name + " " + surname

print("=== КАРТОЧКА ===")
print("Полное имя:", full_name)
print("Длина полного имени:", len(full_name))
print("Возраст через 5 лет:", age + 5)
print("Рост:", height)
print("Первая буква имени:", name[0])
print("Любимая технология:", technology)

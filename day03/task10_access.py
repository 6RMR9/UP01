age = int(input("Введите возраст: "))
registration = input("Есть регистрация? да/нет: ")

if age >= 16 and registration == "да":
    print("Доступ разрешён")
else:
    print("Доступ запрещён")

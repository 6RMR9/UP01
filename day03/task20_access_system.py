age = int(input("Введите возраст: "))
pass_exists = input("Есть пропуск? да/нет: ")
escort = input("Есть сопровождение? да/нет: ")

if age >= 18 and pass_exists == "да":
    print("Доступ разрешён")
elif escort == "да":
    print("Доступ разрешён с сопровождением")
else:
    print("Доступ запрещён")

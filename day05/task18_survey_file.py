name = input("Введите имя: ")
surname = input("Введите фамилию: ")
group = input("Введите группу: ")
speciality = input("Введите специальность: ")

with open("student.txt", "w", encoding="utf-8") as file:
    file.write(name + "\n")
    file.write(surname + "\n")
    file.write(group + "\n")
    file.write(speciality + "\n")

print("Данные сохранены в student.txt")

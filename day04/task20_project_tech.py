title = input("Название проекта: ")
author = input("Имя автора: ")
members = int(input("Количество участников: "))
status = input("Статус проекта: ")
technology = input("Первая технология: ")

project = {
    "title": title,
    "author": author,
    "members": members,
    "status": status,
    "technologies": [technology, "Python", "Git"],
}

print("Проект:", project["title"])
print("Технологии:", project["technologies"])
print("Первая технология:", project["technologies"][0])

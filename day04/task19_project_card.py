title = input("Название проекта: ")
author = input("Имя автора: ")
members = int(input("Количество участников: "))
status = input("Статус проекта: ")

project = {
    "title": title,
    "author": author,
    "members": members,
    "status": status,
}

print("Проект:", project["title"])
print("Автор:", project["author"])
print("Участников:", project["members"])
print("Статус:", project["status"])

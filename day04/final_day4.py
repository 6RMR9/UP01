title = input("Название проекта: ")
author = input("Имя автора: ")
group = input("Группа: ")
members = int(input("Количество участников: "))
status = input("Статус проекта: ")

technologies = ["Python", "Git", "SQLite"]

project = {
    "title": title,
    "author": author,
    "group": group,
    "members": members,
    "status": status,
    "technologies": technologies,
}

print("=== ПРОЕКТ ===")
print("Название:", project["title"])
print("Автор:", project["author"])
print("Участников:", project["members"])
print("Технологии:", project["technologies"])
print("Первая технология:", project["technologies"][0])
print("Последняя технология:", project["technologies"][-1])
print("Количество технологий:", len(project["technologies"]))

new_technology = input("Добавить технологию: ")
project["technologies"].append(new_technology)

check_technology = input("Какую технологию проверить: ")

if check_technology in project["technologies"]:
    print("Технология есть в списке")
else:
    print("Технологии нет в списке")

new_status = input("Новый статус проекта: ")
project["status"] = new_status

print("=== ИТОГОВЫЙ СЛОВАРЬ ===")
print(project)

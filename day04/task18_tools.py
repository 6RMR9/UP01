tools = ["VS Code", "Git", "Python", "Docker"]
print("Список инструментов:", tools)

tool = input("Введите название инструмента: ")

if tool in tools:
    print("Такой инструмент уже есть")
else:
    tools.append(tool)
    print("Инструмент добавлен")
    print("Новый список:", tools)

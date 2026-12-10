project_name = input("Название проекта: ")
participants = int(input("Количество участников: "))
resource_cost = float(input("Стоимость ресурса на одного участника: "))
months = int(input("Количество месяцев: "))
student = input("Ответственный студент: ")

month_cost = participants * resource_cost
total_cost = month_cost * months
name_length = len(project_name)

print("=" * 40)
print("Проект:", project_name)
print("Ответственный:", student)
print("Участников:", participants)
print("Расход за месяц:", month_cost)
print("Общий расход:", total_cost)
print("Длина названия:", name_length)
print("Первый символ:", project_name[0])
print("Последний символ:", project_name[-1])
print("=" * 40)

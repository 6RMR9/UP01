name = input("Имя участника: ")
age = int(input("Возраст: "))
course = input("Курс: ")
consent = input("Согласие на участие? да/нет: ")
score = int(input("Тестовый балл от 0 до 100: "))

if age < 16:
    result = "Возраст не подходит"
elif consent != "да":
    result = "Нет согласия на участие"
elif score < 0 or score > 100:
    result = "Некорректный балл"
elif score >= 90:
    result = "Высокий результат"
elif score >= 70:
    result = "Хороший результат"
elif score >= 50:
    result = "Допустимый результат"
else:
    result = "Результат недостаточен"

print("=== ЗАЯВКА ===")
print("Имя:", name)
print("Курс:", course)
print("Балл:", score)
print("Результат:", result)
print("Заявка обработана.")

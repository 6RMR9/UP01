student = {
    "name": "Лука",
    "group": "1 ИИ 1-11-26",
    "skills": ["Python", "Git", "AI"],
}

print("Имя:", student["name"])
print("Навыки:", student["skills"])
print("Первый навык:", student["skills"][0])
print("Последний навык:", student["skills"][-1])

student["skills"].append("Linux")
print("После добавления:", student["skills"])

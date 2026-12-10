participants = []

for number in range(3):
    name = input("Введите имя участника: ")
    participants.append(name)

with open("participants.txt", "w", encoding="utf-8") as file:
    for name in participants:
        file.write(name + "\n")

print("Список сохранён:", participants)

names = ["Иванов", "Петров", "Сидорова", "Кузнецов", "Смирнова"]
scores = [78, 55, 91, 64, 42]

passed = 0
failed = 0

with open("group_report.txt", "w", encoding="utf-8") as file:
    for i in range(len(names)):
        if scores[i] >= 60:
            status = "зачёт"
            passed = passed + 1
        else:
            status = "незачёт"
            failed = failed + 1
        file.write(names[i] + " — " + str(scores[i]) + " — " + status + "\n")

    file.write("Зачёт: " + str(passed) + "\n")
    file.write("Незачёт: " + str(failed) + "\n")

with open("group_report.txt", "r", encoding="utf-8") as file:
    print(file.read())

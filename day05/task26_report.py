scores = [78, 55, 91, 64, 42]
passed = 0
failed = 0

for score in scores:
    if score >= 60:
        passed = passed + 1
    else:
        failed = failed + 1

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("Зачёт: " + str(passed) + "\n")
    file.write("Незачёт: " + str(failed) + "\n")

with open("report.txt", "r", encoding="utf-8") as file:
    print(file.read())

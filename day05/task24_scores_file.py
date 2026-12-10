scores = [78, 55, 91, 64, 42]

with open("scores.txt", "w", encoding="utf-8") as file:
    for score in scores:
        file.write(str(score) + "\n")

with open("scores.txt", "r", encoding="utf-8") as file:
    print(file.read())

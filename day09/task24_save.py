import pandas as pd

df = pd.read_csv("students.csv")
df = df.rename(columns={"Баллы": "Тестовый балл"})

df.to_csv("all_students_result.csv", index=False, encoding="utf-8")
print("Сохранено в all_students_result.csv")

high_scores = df[df["Тестовый балл"] >= 80]
high_scores.to_csv("high_scores.csv", index=False, encoding="utf-8")
print("Сохранено в high_scores.csv")

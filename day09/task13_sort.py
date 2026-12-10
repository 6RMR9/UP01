import pandas as pd

df = pd.read_csv("students.csv")

print("Сортировка по баллам по возрастанию:")
print(df.sort_values("Баллы"))

print("Сортировка по баллам по убыванию:")
print(df.sort_values("Баллы", ascending=False))

print("Сортировка по группе и баллам:")
print(df.sort_values(["Группа", "Баллы"], ascending=[True, False]))

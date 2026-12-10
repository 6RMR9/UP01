import pandas as pd

df = pd.read_csv("students.csv")

print("Средний балл по группам:")
print(df.groupby("Группа")["Баллы"].mean())

print("Сумма баллов по группам:")
print(df.groupby("Группа")["Баллы"].sum())

print("Минимум и максимум:")
print(df.groupby("Группа")["Баллы"].agg(["min", "max"]))

print("Количество студентов:")
print(df.groupby("Группа")["Баллы"].count())

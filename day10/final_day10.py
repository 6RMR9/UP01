import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("students.csv")

summary = df.groupby("Группа")["Баллы"].agg(["mean", "min", "max", "count"]).reset_index()
print(summary)

attendance = df.groupby("Группа")["Посещено"].mean().reset_index()
print(attendance)

summary.to_csv("group_summary.csv", index=False, encoding="utf-8")
print("Таблица сохранена в group_summary.csv")

plt.bar(summary["Группа"], summary["mean"])
plt.title("Средний балл по группам")
plt.xlabel("Группа")
plt.ylabel("Средний балл")
plt.grid(axis="y")
plt.savefig("group_summary.png")
print("График сохранён в group_summary.png")

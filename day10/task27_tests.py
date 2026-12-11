import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "Группа": ["A", "A", "B", "B", "A", "B"],
    "Имя": ["Анна", "Иван", "Мария", "Пётр", "Ольга", "Сергей"],
    "Тест1": [80, 70, 90, 60, 85, 75],
    "Тест2": [75, 65, 85, 70, 90, 80],
})

summary = df.groupby("Группа")[["Тест1", "Тест2"]].agg(["mean", "min", "max"])
print(summary)
summary.to_csv("tests_summary.csv", encoding="utf-8")
print("Сводка сохранена в tests_summary.csv")

means = df.groupby("Группа")[["Тест1", "Тест2"]].mean()
means.plot(kind="bar")
plt.title("Средний балл по тестам и группам")
plt.xlabel("Группа")
plt.ylabel("Средний балл")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("tests_by_group.png")
print("График сохранён в tests_by_group.png")

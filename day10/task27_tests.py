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

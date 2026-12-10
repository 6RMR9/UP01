import pandas as pd

df = pd.read_csv("students.csv")

average = df.groupby("Группа")["Баллы"].mean().reset_index()
average = average.sort_values("Баллы", ascending=False)
print(average)

average.to_csv("average_by_group.csv", index=False, encoding="utf-8")
print("Сохранено в average_by_group.csv")

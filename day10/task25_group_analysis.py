import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("students.csv")

summary = df.groupby("Группа")["Баллы"].agg(["mean", "min", "max", "count"]).reset_index()
print(summary)

plt.bar(summary["Группа"], summary["mean"])
plt.title("Средний балл по группам")
plt.xlabel("Группа")
plt.ylabel("Баллы")
plt.grid(axis="y")
plt.savefig("group_analysis.png")
print("Сохранено в group_analysis.png")

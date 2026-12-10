import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("students.csv")
average = df.groupby("Группа")["Баллы"].mean()

plt.bar(average.index, average.values)
plt.title("Средний балл по группам")
plt.xlabel("Группа")
plt.ylabel("Баллы")
plt.grid(axis="y")
plt.savefig("average_by_group.png")
print("Сохранено в average_by_group.png")

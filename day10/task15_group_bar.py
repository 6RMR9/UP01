import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("students.csv")
average = df.groupby("Группа")["Баллы"].mean()

plt.bar(average.index, average.values)
plt.title("Средний балл по группам")
plt.xlabel("Группа")
plt.ylabel("Средний балл")
plt.grid(axis="y")
plt.savefig("group_bar.png")
print("График сохранён в group_bar.png")

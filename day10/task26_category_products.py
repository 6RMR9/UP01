import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "Категория": ["Ноутбуки", "Ноутбуки", "Мыши", "Мыши", "Мониторы", "Мониторы"],
    "Товар": ["A", "B", "C", "D", "E", "F"],
    "Цена": [60000, 75000, 1500, 2500, 20000, 30000],
    "Количество": [3, 2, 10, 5, 4, 2],
})

summary = df.groupby("Категория").agg({"Цена": "mean", "Количество": "sum"}).reset_index()
print(summary)

plt.bar(summary["Категория"], summary["Цена"])
plt.title("Средняя цена по категориям")
plt.xlabel("Категория")
plt.ylabel("Цена")
plt.grid(axis="y")
plt.savefig("categories.png")
print("Сохранено в categories.png")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

categories = ["Python", "Java", "C++"]
values = [85, 70, 60]

plt.bar(categories, values)
plt.title("Популярность языков")
plt.xlabel("Язык")
plt.ylabel("Баллы")
plt.grid(axis="y")
plt.savefig("bar_chart.png")
print("График сохранён в bar_chart.png")

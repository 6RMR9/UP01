import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

print("Сумма:", df["Баллы"].sum())
print("Среднее:", df["Баллы"].mean())
print("Минимум:", df["Баллы"].min())
print("Максимум:", df["Баллы"].max())
print("Количество:", df["Баллы"].count())
print(df.head(2))
print(df.tail(2))
print(df.info())
print(df.describe())

import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария", "Пётр"],
    "Баллы": [80, 90, 75, 65],
})

result = df[(df["Баллы"] >= 70) & (df["Баллы"] <= 90)]
print(result)

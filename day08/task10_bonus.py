import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

df["Баллы+5"] = df["Баллы"] + 5
print(df)

import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

print(df.iloc[0:2])

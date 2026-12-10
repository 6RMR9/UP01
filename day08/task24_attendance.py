import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

df["Посещено занятий"] = [18, 15, 20]
print(df)

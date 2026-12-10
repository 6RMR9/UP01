import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

print("loc[0]:")
print(df.loc[0])
print("iloc[1]:")
print(df.iloc[1])
print("Значение loc[0, Имя]:", df.loc[0, "Имя"])
print("Первые две строки:")
print(df.iloc[0:2])

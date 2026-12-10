import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

print("head:")
print(df.head(2))
print("tail:")
print(df.tail(2))
print("info:")
print(df.info())
print("describe:")
print(df.describe())

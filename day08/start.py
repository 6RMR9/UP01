import pandas as pd

scores = pd.Series([78, 55, 91, 64, 42])
print(scores)

data = {
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
}
df = pd.DataFrame(data)
print(df)
print("shape:", df.shape)
print("columns:", list(df.columns))
print("index:", list(df.index))
print(df["Баллы"])
print(df[["Имя", "Баллы"]])

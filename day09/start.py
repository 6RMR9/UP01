import pandas as pd

df = pd.read_csv("students.csv")
print(df)
print("Первые 3 строки:")
print(df.head(3))
print("Последние 2 строки:")
print(df.tail(2))
print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes)
print("info:")
print(df.info())

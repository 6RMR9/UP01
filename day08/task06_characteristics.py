import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван", "Мария"],
    "Баллы": [80, 90, 75],
})

print("shape:", df.shape)
print("columns:", list(df.columns))
print("index:", list(df.index))

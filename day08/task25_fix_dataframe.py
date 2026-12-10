import pandas as pd

data = {
    "Имя": ["Анна", "Иван"],
    "Баллы": [80, 90],
}
df = pd.DataFrame(data)

print(df["Баллы"])
print(df["Имя"])

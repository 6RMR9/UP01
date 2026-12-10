import pandas as pd

df = pd.DataFrame({
    "Имя": ["Анна", "Иван"],
    "Баллы": [80, 90],
})

print(df[df["Баллы"] == 80])
print(df[(df["Баллы"] >= 70) & (df["Баллы"] <= 90)])

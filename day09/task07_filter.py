import pandas as pd

df = pd.read_csv("students.csv")

print("Баллы 80 и выше:")
print(df[df["Баллы"] >= 80])

print("Посещено меньше 16:")
print(df[df["Посещено"] < 16])

print("Баллы >= 75 и посещено >= 16:")
print(df[(df["Баллы"] >= 75) & (df["Посещено"] >= 16)])

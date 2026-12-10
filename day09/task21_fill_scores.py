import pandas as pd

df = pd.read_csv("students_missing.csv")

df["Баллы"] = df["Баллы"].fillna(df["Баллы"].mean())
print(df)

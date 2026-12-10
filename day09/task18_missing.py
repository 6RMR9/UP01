import pandas as pd

df = pd.read_csv("students_missing.csv")

print("Таблица с пропусками:")
print(df)
print("isna():")
print(df.isna())
print("Количество пропусков по столбцам:")
print(df.isna().sum())

filled = df.copy()
filled["Баллы"] = filled["Баллы"].fillna(filled["Баллы"].mean())
filled["Посещено"] = filled["Посещено"].fillna(filled["Посещено"].mean())
print("После fillna:")
print(filled)

dropped = df.dropna().reset_index(drop=True)
print("После dropna:")
print(dropped)

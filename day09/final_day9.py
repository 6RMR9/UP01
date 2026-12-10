import pandas as pd

df = pd.read_csv("students_missing.csv")

print("Первые 5 строк:")
print(df.head())
print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes)
print("info:")
print(df.info())
print("Пропуски по столбцам:")
print(df.isna().sum())

df["Баллы"] = df["Баллы"].fillna(df["Баллы"].mean())
df["Посещено"] = df["Посещено"].fillna(df["Посещено"].mean())
df["Пропущено"] = 20 - df["Посещено"]
df["Процент посещаемости"] = (df["Посещено"] / 20 * 100).round(1)

print("После обработки пропусков:")
print(df)
print("Средний балл:", df["Баллы"].mean())
print("Минимальный балл:", df["Баллы"].min())
print("Максимальный балл:", df["Баллы"].max())

high_scores = df[df["Баллы"] >= 80].reset_index(drop=True)
group_one = df[df["Группа"] == "1ИИ-1"].reset_index(drop=True)

print("Баллы 80 и выше:")
print(high_scores)
print("Группа 1ИИ-1:")
print(group_one)

sorted_df = df.sort_values("Баллы", ascending=False)
print("Сортировка по баллам:")
print(sorted_df)

sorted_df.to_csv("final_result_day9.csv", index=False, encoding="utf-8")
print("Сохранено в final_result_day9.csv")

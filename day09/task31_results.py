import pandas as pd

df = pd.read_csv("results.csv")
print(df)
print("shape:", df.shape)
print("columns:", list(df.columns))

df["Процент посещаемости"] = (df["Посещено"] / 20 * 100).round(1)
filtered = df[df["Баллы"] >= 70]
filtered = filtered.sort_values("Баллы", ascending=False)

print("Баллы 70 и выше:")
print(filtered)

filtered.to_csv("results_filtered.csv", index=False, encoding="utf-8")
print("Сохранено в results_filtered.csv")

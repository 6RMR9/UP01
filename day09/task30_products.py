import pandas as pd

df = pd.read_csv("products.csv")
df["Стоимость"] = df["Цена"] * df["Количество"]
df = df.sort_values("Стоимость", ascending=False)

print(df)
print("Товары дороже 4000:")
print(df[df["Цена"] > 4000])

df.to_csv("products_result.csv", index=False, encoding="utf-8")
print("Сохранено в products_result.csv")

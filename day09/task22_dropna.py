import pandas as pd

df = pd.read_csv("students_missing.csv")

result = df.dropna().reset_index(drop=True)
print(result)

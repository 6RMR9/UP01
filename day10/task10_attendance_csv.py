import pandas as pd

df = pd.read_csv("students.csv")

attendance = df.groupby("Группа")["Посещено"].mean().reset_index()
print(attendance)
attendance.to_csv("average_attendance.csv", index=False, encoding="utf-8")

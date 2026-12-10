import numpy as np

sales = np.array([
    [10, 20, 30, 40],
    [15, 25, 35, 45],
    [20, 30, 40, 50],
])

print("Общая сумма:", np.sum(sales))
print("Суммы по дням:", np.sum(sales, axis=1))
print("Суммы по товарам:", np.sum(sales, axis=0))
print("Среднее:", np.mean(sales))

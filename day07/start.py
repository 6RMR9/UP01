import numpy as np

table = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print(table)
print("shape:", table.shape)
print("ndim:", table.ndim)
print("size:", table.size)
print("Элемент [1, 2]:", table[1, 2])
print("Первая строка:", table[0])
print("Второй столбец:", table[:, 1])
print("Срез:", table[:, 1:3])
print("Сумма по столбцам:", np.sum(table, axis=0))
print("Сумма по строкам:", np.sum(table, axis=1))

import numpy as np

# 12 элементов нельзя разложить в 5 строк по 3 элемента:
# 5 * 3 = 15, а элементов только 12.
numbers = np.arange(1, 13)
table = numbers.reshape(3, 4)
print(table)

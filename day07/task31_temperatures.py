import numpy as np

temperatures = np.array([
    [18, 20, 22, 19, 21],
    [17, 19, 21, 18, 20],
    [15, 18, 20, 17, 19],
])

average = np.mean(temperatures)
print("Среднее по дням:", np.mean(temperatures, axis=1))
print("Среднее по столбцам:", np.mean(temperatures, axis=0))
print("Выше общего среднего:", temperatures[temperatures > average])

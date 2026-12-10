import numpy as np

results = np.array([
    [78, 55, 91, 64, 42],
    [88, 70, 95, 60, 83],
    [65, 72, 58, 90, 77],
])

print("Исходная таблица:")
print(results)
print("shape:", results.shape)
print("ndim:", results.ndim)
print("size:", results.size)
print("Общее среднее:", np.mean(results))
print("Среднее по группам:", np.mean(results, axis=1))
print("Среднее по заданиям:", np.mean(results, axis=0))
print("Минимум:", np.min(results))
print("Максимум:", np.max(results))
print("60 и выше:", results[results >= 60])
print("Ниже общего среднего:", results[results < np.mean(results)])
print("Первая строка:", results[0])
print("Последний столбец:", results[:, -1])
print("Фрагмент 2x2:")
print(results[0:2, 0:2])

results[1, 2] = 99
print("После замены одного значения:")
print(results)

new_results = results + 5
print("После увеличения на 5:")
print(new_results)
print("Новое общее среднее:", np.mean(new_results))

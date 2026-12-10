import numpy as np

data = np.array([
    [45, 60, 72],
    [88, 51, 95],
    [50, 80, 65],
])

result = data[(data >= 50) & (data <= 80)]
print(result)

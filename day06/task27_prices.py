import numpy as np

prices = np.array([100.0, 250.0, 400.0, 150.0, 320.0, 90.0])
new_prices = prices * 1.07

print("Старые цены:", prices)
print("Новые цены:", new_prices)
print("Средняя новая цена:", np.mean(new_prices))

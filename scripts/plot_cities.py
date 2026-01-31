import pandas as pd
import matplotlib.pyplot as plt

# 1. Загружаем данные
df = pd.read_csv("data/subscriptions.csv")

# 2. Готовим данные (группируем город и сумму)
city_revenue = df.groupby("city")["price"].sum().sort_values()

# 3. Рисуем график
city_revenue.plot(kind="barh", color="skyblue", figsize=(10, 6))

# 4. Добавляем красоту
plt.title("Выручка по городам (AZN)")
plt.xlabel("Сумма выручки")
plt.ylabel("Город")
plt.grid(axis="x", linestyle="--", alpha=0.7)

# 5. Показываем результат
plt.tight_layout()
plt.show()

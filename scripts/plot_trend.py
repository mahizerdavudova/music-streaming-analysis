import pandas as pd
import matplotlib.pyplot as plt

# 1. Загружаем данные
df = pd.read_csv("data/subscriptions.csv")

# 2. ОЧЕНЬ ВАЖНО: Превращаем текст в даты (то, что мы обсуждали)
df["subscription_date"] = pd.to_datetime(df["subscription_date"])

# 3. Группируем выручку по дням
trend = df.groupby("subscription_date")["price"].sum().sort_index()

# 4. Строим график
plt.figure(figsize=(12, 6))
plt.plot(trend.index, trend.values, marker="o", color="red", linewidth=2)

# 5. Оформление
plt.title("Аномальный пик выручки в Январе", fontsize=14)
plt.xlabel("Дата подписки")
plt.ylabel("Сумма (AZN)")
plt.grid(True, linestyle="--", alpha=0.6)

# Настраиваем отображение дат, чтобы они не накладывались друг на друга
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

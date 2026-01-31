import pandas as pd
import random

# Списки для случайного выбора
cities = ["Baku", "Moscow", "Tashkent", "Almaty", "Volgograd", "Berlin", "Zagatala"]
services = ["music", "kinopoisk", "afisha", "plus_multi"]

# Создаем пустой список для новых данных
new_data = []

# Генерируем 100 новых строк
for i in range(7, 107):  # Начинаем с id 7, так как 1-6 у нас уже есть
    new_data.append(
        {
            "user_id": i,
            "service": random.choice(services),
            "city": random.choice(cities),
            "subscription_date": "2026-01-22",  # Дата сегодня
            "price": random.choice([0, 199, 299, 399]),
            "is_active": random.choice([True, False]),
        }
    )

# Превращаем в таблицу
df_new = pd.DataFrame(new_data)

# Читаем твой старый файл
df_old = pd.read_csv("data/subscriptions.csv")

# Соединяем старые 6 строк и новые 100
df_final = pd.concat([df_old, df_new], ignore_index=True)

# Сохраняем обратно в CSV
df_final.to_csv("data/subscriptions.csv", index=False)

print(f"Готово! Теперь в  базе {len(df_final)} строк.")
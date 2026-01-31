import pandas as pd
import sqlite3
import os
import sys

# Настройки для красивого вывода в терминал
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

# 1. Загрузка данных
file_path = "data/subscriptions.csv"

if not os.path.exists(file_path):
    print(f"!!! ОШИБКА: Файл {file_path} не найден. Проверь папку data! !!!")
    sys.exit(1)  # Выходим из скрипта с кодом ошибки

try:
    df = pd.read_csv(file_path)
    print("Данные успешно загружены!")
except Exception as e:
    print(f"!!! ОШИБКА при чтении CSV: {e} !!!")
    sys.exit(1)

# 2. Анализ данных
print("\n--- АНАЛИЗ ДАННЫХ ---")
print(f"Общая выручка: {df['price'].sum()} AZN")
print(f"Активных пользователей: {df[df['is_active'] == 1].shape[0]}")

# 3. Сортировка и Сводная таблица (Pivot)
# Группируем, сбрасываем индексы для сортировки
report = df.groupby(["city", "service"])["price"].sum().reset_index()

# Сортируем: Город (А-Я), Цена (от меньшей к большей)
report = report.sort_values(by=["city", "price"], ascending=[True, True])

# Превращаем в красивую таблицу
pivot_report = report.pivot(index="city", columns="service", values="price").fillna(0)

print("\n--- ИТОГОВЫЙ ОТЧЕТ (Сводная таблица) ---")
print(pivot_report)

# Анализ по датам
df["subscription_date"] = pd.to_datetime(
    df["subscription_date"]
)  # Превращаем текст в дату
daily_revenue = df.groupby("subscription_date")["price"].sum()

print("\n--- ДИНАМИКА ВЫРУЧКИ ПО ДНЯМ (Последние 5) ---")
print(daily_revenue.tail(5))

# 4. Сохранение в SQL
conn = sqlite3.connect("streaming_service.db")
df.to_sql("subscriptions", conn, if_exists="replace", index=False)
conn.close()

print("\nДанные успешно обновлены в streaming_service.db!")

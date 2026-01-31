import sqlite3
import pandas as pd

# Настройки, чтобы таблица не склеивалась в точки
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

# Подключаемся к базе
conn = sqlite3.connect("streaming_service.db")

# Пишем запрос: выбрать 10 последних записей
query = "SELECT * FROM subscriptions LIMIT 10"

# Читаем данные через pandas
df = pd.read_sql_query(query, conn)

print("\n--- ПОСЛЕДНИЕ 10 ЗАПИСЕЙ В БАЗЕ ---")
print(df)

conn.close()

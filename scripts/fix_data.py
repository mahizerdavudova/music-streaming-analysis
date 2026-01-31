import sqlite3

conn = sqlite3.connect("streaming_service.db")
cursor = conn.cursor()

# SQL запрос: заменить неправильный город на правильный
sql_fix = "UPDATE subscriptions SET city = 'Volgograd' WHERE city = 'Volqoqrad'"

cursor.execute(sql_fix)
conn.commit()  # Обязательно сохраняем изменения!

print(f"Исправлено строк: {cursor.rowcount}")
conn.close()

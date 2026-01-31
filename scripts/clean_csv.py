import pandas as pd

# 1. СНАЧАЛА создаем df (читаем файл)
df = pd.read_csv("data/subscriptions.csv")

# 2. ПОТОМ исправляем данные в df
# (Pylance теперь видит, что df существует)
df["city"] = df["city"].astype(str).str.strip().str.lower()

corrections = {"volqoqrad": "volgograd", "volqograd": "volgograd"}

df["city"] = df["city"].replace(corrections)
df["city"] = df["city"].str.capitalize()

print("CSV-файл успешно очищен от опечаток!")

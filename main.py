import os
import subprocess
import logging
from datetime import datetime

# 1. Настраиваем логирование (запись в файл и вывод в терминал)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("pipeline.log", mode="a", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)


def run_script(script_path):
    """
    Запускает скрипт и возвращает True, если всё прошло успешно,
    или False, если произошла ошибка.
    """
    logging.info(f"Запуск скрипта: {script_path}")

    # Запускаем внешний процесс
    result = subprocess.run(["python3", script_path], capture_output=True, text=True)

    if result.returncode == 0:
        logging.info(f"Успешно завершено: {script_path}")
        return True  # Сообщаем, что всё ок
    else:
        # Если скрипт упал, записываем причину
        logging.error(f"ОШИБКА в {script_path}: {result.stderr}")
        return False  # Сообщаем о сбое


def main():
    logging.info("=== СТАРТ ПАЙПЛАЙНА ===")

    # 1. Этап очистки данных
    if not run_script("scripts/clean_csv.py"):
        logging.critical("Пайплайн прерван на этапе очистки!")
        return

    # 2. Этап загрузки в базу данных
    if not run_script("scripts/load_data.py"):
        logging.critical(
            "Критическая ошибка: данные не загружены. Останавливаем пайплайн."
        )
        return  # Дальше не идем, графики не строим

    # 3. Этап визуализации (только если данные на месте)
    run_script("scripts/plot_cities.py")
    run_script("scripts/plot_trend.py")

    logging.info("=== ПАЙПЛАЙН ЗАВЕРШЕН УСПЕШНО ===")


if __name__ == "__main__":
    main()

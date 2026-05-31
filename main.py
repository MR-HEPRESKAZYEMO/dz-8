#Завдання2
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)

date = datetime.now().strftime("%Y-%m-%d")

logging.info("Сьогоднішня дата: " + date)

#Завдання2

import logging

logging.basicConfig(level=logging.ERROR)

try:
    a = int(input("Введіть число: "))
    b = 10 / a
    print(b)

except Exception as error:
    logging.error("Помилка: " + str(error))
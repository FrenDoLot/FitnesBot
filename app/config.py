import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = os.getenv("REDIS_PORT")

ADMIN_ID = int(os.getenv("ADMIN_ID", 0))

# Режим тестирования:
# True  -> следующая тренировка доступна через 30 секунд
# False -> следующая тренировка доступна через 24 часа
TEST_MODE = True

WAIT_SECONDS = 10 if TEST_MODE else 24 * 60 * 60
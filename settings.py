import os


def load_env(filepath=".env"):
    if not os.path.exists(filepath):
        return
    with open(filepath, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            # Пропускаем пустые строки и комментарии
            if not line or line.startswith("#"):
                continue
            # Делим строку по первому знаку '='
            key, value = line.split("=", 1)
            # Убираем лишние пробелы и кавычки по краям, записываем в окружение
            os.environ[key.strip()] = value.strip().strip('"').strip("'")


load_env()

TOKEN = os.getenv("TOKEN")

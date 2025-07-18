import logging
import os
import sys
from datetime import datetime

class LoggerFactory:
    @staticmethod
    def get_logger(name=__name__, log_dir='logs', level=logging.INFO):
        logger = logging.getLogger(name)
        logger.setLevel(level)

        if logger.hasHandlers():
            logger.handlers.clear()

        # Создаем папку logs если нет
        os.makedirs(log_dir, exist_ok=True)

        # Генерируем уникальное имя файла с timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = os.path.join(log_dir, f'app_{timestamp}.log')

        formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')

        # Console handler (UTF-8)
        ch = logging.StreamHandler(stream=sys.stdout)
        ch.setLevel(level)
        ch.setFormatter(formatter)
        try:
            ch.stream.reconfigure(encoding='utf-8')
        except AttributeError:
            pass
        logger.addHandler(ch)

        # File handler с новым файлом каждый раз
        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(level)
        fh.setFormatter(formatter)
        logger.addHandler(fh)

        return logger

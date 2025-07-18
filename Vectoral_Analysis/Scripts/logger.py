import logging
import os
import sys

class LoggerFactory:
    @staticmethod
    def get_logger(name=__name__, log_file='logs/app.log', level=logging.INFO):
        logger = logging.getLogger(name)
        logger.setLevel(level)

        if not logger.handlers:
            os.makedirs(os.path.dirname(log_file), exist_ok=True)

            formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')

            # Console handler (UTF-8 explicitly)
            ch = logging.StreamHandler(stream=sys.stdout)
            ch.setLevel(level)
            ch.setFormatter(formatter)
            ch.stream.reconfigure(encoding='utf-8')  # <== ВАЖНО
            logger.addHandler(ch)

            # File handler
            fh = logging.FileHandler(log_file, encoding='utf-8')
            fh.setLevel(level)
            fh.setFormatter(formatter)
            logger.addHandler(fh)

        return logger

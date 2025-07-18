import logging
import os

class LoggerFactory:
    @staticmethod
    def get_logger(name=__name__, log_file='logs/app.log', level=logging.INFO):
        logger = logging.getLogger(name)
        logger.setLevel(level)

        if not logger.handlers:
            os.makedirs(os.path.dirname(log_file), exist_ok=True)

            formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')

            # Console handler
            ch = logging.StreamHandler()
            ch.setLevel(level)
            ch.setFormatter(formatter)
            logger.addHandler(ch)

            # File handler
            fh = logging.FileHandler(log_file)
            fh.setLevel(level)
            fh.setFormatter(formatter)
            logger.addHandler(fh)

        return logger

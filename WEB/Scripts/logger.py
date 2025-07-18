import logging
import os
import sys
from datetime import datetime

class LoggerFactory:
    @staticmethod
    def get_logger(name=__name__, level=logging.INFO):
        logger = logging.getLogger(name)
        logger.setLevel(level)

        if logger.hasHandlers():
            logger.handlers.clear()

        # === NEW FIX: calculate PROJECT_ROOT dynamically ===
        current_dir = os.path.abspath(os.path.dirname(__file__))
        project_root = os.path.abspath(os.path.join(current_dir, "..", ".."))  # <- Vectoral Analysis
        log_dir = os.path.join(project_root, "WEB", "logs")
        os.makedirs(log_dir, exist_ok=True)

        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = os.path.join(log_dir, f'app_{timestamp}.log')

        formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')

        ch = logging.StreamHandler(stream=sys.stdout)
        ch.setLevel(level)
        ch.setFormatter(formatter)
        try:
            ch.stream.reconfigure(encoding='utf-8')
        except AttributeError:
            pass
        logger.addHandler(ch)

        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(level)
        fh.setFormatter(formatter)
        logger.addHandler(fh)

        return logger

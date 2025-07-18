import logging
import os
import sys
from datetime import datetime

class LoggerFactory:
    @staticmethod
    def get_logger(name=__name__, log_dir='logs', level=logging.INFO):
        logger = logging.getLogger(name)
        logger.setLevel(level)  # Set the logging level (e.g. INFO, DEBUG, etc.)

        # Remove old handlers if logger already exists (prevents duplicate logs)
        if logger.hasHandlers():
            logger.handlers.clear()

        # Ensure the log directory exists
        os.makedirs(log_dir, exist_ok=True)

        # Generate a unique log file name based on current timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = os.path.join(log_dir, f'app_{timestamp}.log')

        # Define log message format
        formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')

        # Console handler setup
        ch = logging.StreamHandler(stream=sys.stdout)
        ch.setLevel(level)
        ch.setFormatter(formatter)

        # Ensure UTF-8 encoding for console output (important for non-ASCII characters)
        try:
            ch.stream.reconfigure(encoding='utf-8')
        except AttributeError:
            pass  # Older Python versions may not support reconfigure()

        logger.addHandler(ch)  # Attach console handler to logger

        # File handler setup
        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(level)
        fh.setFormatter(formatter)
        logger.addHandler(fh)  # Attach file handler to logger

        return logger  # Return fully configured logger instance

import logging
import os
from config.config import LOG_PATH

def get_logger(name = __name__):

    logger = logging.getLogger(name)

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        logger.propagate = False

        log_dir = os.path.dirname(LOG_PATH)

        if not os.path.dirname(log_dir):
            os.makedirs(log_dir)
        
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        file_handler = logging.FileHandler(LOG_PATH)
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger